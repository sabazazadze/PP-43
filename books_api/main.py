from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_db
from models import Book
from schemas import BookCreate, BookFilter, BookRead, BookUpdate

app = FastAPI(title="Books API")

DB = Annotated[Session, Depends(get_db)]


def get_book_or_404(book_id: int, db: DB) -> Book:
    book = db.get(Book, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="წიგნი ვერ მოიძებნა")
    return book


ExistingBook = Annotated[Book, Depends(get_book_or_404)]


@app.post("/books", response_model=BookRead, status_code=status.HTTP_201_CREATED)
def create_book(data: BookCreate, db: DB):
    book = Book(**data.model_dump())
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


@app.get("/books", response_model=list[BookRead])
def list_books(filters: Annotated[BookFilter, Query()], db: DB):
    query = select(Book)
    if filters.price_from is not None:
        query = query.where(Book.price >= filters.price_from)
    if filters.price_to is not None:
        query = query.where(Book.price <= filters.price_to)

    query = (
        query.order_by(Book.id)
        .offset((filters.page - 1) * filters.size)
        .limit(filters.size)
    )
    return db.scalars(query).all()


@app.get("/books/{book_id}", response_model=BookRead)
def get_book(book: ExistingBook):
    return book


@app.put("/books/{book_id}", response_model=BookRead)
def replace_book(data: BookCreate, book: ExistingBook, db: DB):
    for field, value in data.model_dump().items():
        setattr(book, field, value)
    db.commit()
    db.refresh(book)
    return book


@app.patch("/books/{book_id}", response_model=BookRead)
def update_book(data: BookUpdate, book: ExistingBook, db: DB):
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(book, field, value)
    db.commit()
    db.refresh(book)
    return book


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book: ExistingBook, db: DB):
    db.delete(book)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
