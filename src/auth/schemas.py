from pydantic import BaseModel , Field
import uuid
from datetime import datetime 
from typing import List
from src.books.schemas import Book
from src.reviews.schemas import ReviewModel

class UserCreateModel(BaseModel):
    firstname : str = Field(max_length = 25)
    lastname : str = Field(max_length = 25)
    username : str = Field(max_length = 8)
    email : str = Field(max_length = 50)
    password : str = Field(max_length = 8)
    
class UserModel(BaseModel):
    uid         : uuid.UUID 
    username    :   str
    email       :   str
    firstname   :   str
    lastname    :   str
    is_verified :   bool 
    password_hash : str = Field(exclude = True)
    created_at  :   datetime 
    updated_at  :   datetime 

class UserBooksModel(UserModel):
   books : List[Book]
   reviews : List[ReviewModel]

class UserLoginModel(BaseModel):
    email : str = Field(max_length = 50)
    password : str = Field(max_length = 8)