from src.db.models import Reviews
from src.auth.service import Userservice
from src.books.service import BookService
from sqlmodel.ext.asyncio.session import AsyncSession
from .schemas import ReviewCreateModel
from fastapi.exceptions import HTTPException
from fastapi import status
import logging
from src.errors import BookNotFound , UserNotFound , BooklyException

book_service = BookService()
user_service = Userservice()

class ReviewService:
    async def add_review_to_book(self, user_email, book_uid, review_data, session):
        try:
            book = await book_service.get_book(book_uid=book_uid, session=session)
            user = await user_service.get_user_by_email(email=user_email, session=session)

            if not book:
                raise BookNotFound()
            if not user:
                raise UserNotFound()

            review_data_dict = review_data.model_dump()
            new_review = Reviews(**review_data_dict)
            new_review.user = user
            new_review.book = book

            session.add(new_review)
            await session.commit()
            await session.refresh(new_review)
            return new_review

        except (HTTPException, BooklyException):   
            raise
        except Exception as e:
            logging.exception(e)
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="OOPS...Something went Wrong"
            )