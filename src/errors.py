from typing import Any, Callable
from fastapi.requests import Request
from fastapi.responses import JSONResponse


class BooklyException(Exception):
    """This is the base class for all bookly errors"""
    pass


class InvalidToken(BooklyException):
    """User has provided an invalid or expired token"""
    pass


class RevokedToken(BooklyException):
    """User has provided a token which has been revoked"""
    pass


class AccessTokenRequired(BooklyException):
    """User has provided a refresh token when an access token was required"""
    pass


class RefreshTokenRequired(BooklyException):
    """User has provided an access token when a refresh token was required"""
    pass


class UserAlreadyExists(BooklyException):
    """User has provided an email which already exists"""
    pass


class InsufficientPermission(BooklyException):
    """User does not have the necessary permission to perform an action"""
    pass


class InvalidCredentials(BooklyException):
    """User has provided the wrong email or password during login"""
    pass


class BookNotFound(BooklyException):
    """Book Not Found"""
    pass


class UserNotFound(BooklyException):
    """User Not Found"""
    pass


def create_exception_handler(status_code: int, initial_detail: Any) -> Callable[[Request, Exception], JSONResponse]:

    async def exception_handler(request: Request, exc: BooklyException):

        return JSONResponse(
            content=initial_detail,
            status_code=status_code
        )

    return exception_handler