from pydantic import BaseModel , Field
from typing import Optional
import uuid
from datetime import datetime


class ReviewModel(BaseModel):
    uid: uuid.UUID
    user_id: Optional[uuid.UUID] 
    book_id: Optional[uuid.UUID] 
    rating: int  = Field(ge=1, le=5)
    review: str 
    created_at: datetime 
    updated_at: datetime 


class ReviewCreateModel(BaseModel):
    rating: int  = Field(ge=1, le=5)
    review: str 

