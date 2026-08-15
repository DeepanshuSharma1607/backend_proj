from sqlmodel import SQLModel , Field , Column , Relationship
from datetime import datetime , date
import sqlalchemy.dialects.postgresql as pg
from typing import Optional , List
import uuid

class User(SQLModel , table = True):
    __tablename__ = "users"
    uid         : uuid.UUID = Field(
                        sa_column=Column(
                            pg.UUID,
                            nullable = False,
                            primary_key = True,
                            default = uuid.uuid4
                        )
                    )
    username    :   str
    email       :   str
    firstname   :   str
    lastname    :   str
    is_verified :   bool = Field(default = False)
    role        : str = Field(sa_column=Column(
        pg.VARCHAR , nullable = False , server_default = "user"
    ))
    password_hash : str = Field(exclude = True)
    created_at  :   datetime = Field(sa_column=Column(pg.TIMESTAMP,default = datetime.now))
    updated_at  :   datetime = Field(sa_column=Column(pg.TIMESTAMP,default = datetime.now))
    books: List["Book"] = Relationship(back_populates="user", sa_relationship_kwargs={'lazy': 'selectin'})
    reviews: List["Reviews"] = Relationship(back_populates="user", sa_relationship_kwargs={'lazy': 'selectin'})

    def __repr__(self):
        return f"<User {self.username}>"

class Book(SQLModel , table = True):
    __tablename__ = "books"

    uid : uuid.UUID = Field(
        sa_column=Column(
            pg.UUID,
            nullable = False,
            primary_key = True,
            default = uuid.uuid4
        )
    )
    user_id : Optional[uuid.UUID] = Field(default = None , foreign_key = "users.uid")
    title : str
    author  :str
    publisher  :str
    published_date : date
    page_count : int
    language : str
    created_at : datetime = Field(sa_column=Column(pg.TIMESTAMP,default = datetime.now))
    updated_at : datetime = Field(sa_column=Column(pg.TIMESTAMP,default = datetime.now))
    user: Optional[User] = Relationship(back_populates="books")
    reviews: List["Reviews"] = Relationship(back_populates="book")

    def __repr__(self):
        return f"<BOOK {self.title}>"

class Reviews(SQLModel, table=True):
    __tablename__ = "reviews"

    uid: uuid.UUID = Field(
        sa_column=Column(
            pg.UUID,
            nullable=False,
            primary_key=True,
            default=uuid.uuid4
        )
    )

    user_id: Optional[uuid.UUID] = Field(
        default=None,
        foreign_key="users.uid"
    )

    book_id: Optional[uuid.UUID] = Field(
        default=None,
        foreign_key="books.uid"
    )

    rating: int = Field(ge=1, le=5)

    review: str

    created_at: datetime = Field(
        sa_column=Column(
            pg.TIMESTAMP,
            default=datetime.now
        )
    )

    updated_at: datetime = Field(
        sa_column=Column(
            pg.TIMESTAMP,
            default=datetime.now
        )
    )

    user: Optional["User"] = Relationship(
        back_populates="reviews"
    )

    book: Optional["Book"] = Relationship(
        back_populates="reviews"
    )

    def __repr__(self):
        return f"<Review for Book {self.book_id} by user {self.user_id}>"
