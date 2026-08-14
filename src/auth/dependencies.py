from fastapi.security import HTTPBearer 
from fastapi import Request, status , Depends
from fastapi.security.http import HTTPAuthorizationCredentials
from .utils import decode_token
from fastapi.exceptions import HTTPException
from src.db.redis import token_in_blocklist
from sqlmodel.ext.asyncio.session import AsyncSession
from src.db.main import get_session
from .service import Userservice
from src.db.models import User 
from typing import List

user_service = Userservice()

class TokenBearer(HTTPBearer):

    def __init__(self, auto_error: bool = True):
        super().__init__(auto_error=auto_error)

    async def __call__(self, request: Request) -> dict | None:
        creds = await super().__call__(request)
        token = creds.credentials

        token_data = decode_token(token)

        if not self.token_valid(token_data):

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail = {
                        "error" : "This token has been invalid or revoked",
                        "resolution" : "Please get new token"
                        }
                    )
        token_jti = token_data.get('jti')

        if not token_jti or await token_in_blocklist(token_jti):
            raise HTTPException(
                            status_code=status.HTTP_403_FORBIDDEN,
                            detail = {
                                "error" : "This token has been invalid or revoked",
                                "resolution" : "Please get new token"
                                    }
                        )

        self.verify_token_data(token_data)

        return token_data

    def token_valid(self, token_data: dict | None) -> bool:
        return token_data is not None

    def verify_token_data(self , token_data):
          raise NotImplementedError("Please Override this method in child classes")



class AccessTokenBearer(TokenBearer):

    def verify_token_data(self, token_data: dict) -> None:

        if token_data.get('refresh') is True:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Please provide an access token, not a refresh token"
            )


class RefreshTokenBearer(TokenBearer):

    def verify_token_data(self, token_data: dict) -> None:

        if token_data.get('refresh') is not True:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Please provide a valid refresh token"
            )


async def get_current_user(token_details : dict = Depends(AccessTokenBearer()),
                     session : AsyncSession = Depends(get_session)):
    
    user_email = token_details['user']['email']

    user = await user_service.get_user_by_email(user_email , session)

    return user


class RoleChecker:
    def __init__(self , allowed_roles : List[str]):

        self.allowed_roles = allowed_roles

    def __call__(self ,  current_user: User = Depends(get_current_user)) :

        if current_user.role in self.allowed_roles:
            return True

        raise HTTPException(
            status_code = status.HTTP_403_FORBIDDEN,
            detail = "operation not permitted"
        )

     