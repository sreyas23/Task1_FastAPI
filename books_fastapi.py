## Built a Fast API which returns list of Books and takes book as input and returns additional details of the book.
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Books API with FastAPI")

class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int

books_db = [
    Book(id=1, title="Atomic Habits", author="James Clear", year=2018),
    Book(id=2, title="Clean Code", author="Robert C. Martin", year=2008),
    Book(id=3, title="The Alchemist", author="Paulo Coelho", year=1988)
]

@app.get("/")
def home():
    return {"message": "Welcome to the FastAPI Books API"}


@app.get("/books", response_model=List[Book])
def get_books():
    return books_db

#Built a REST API which takes book as input and returns additional details of the book.
@app.post("/books/details")
def get_book_details(book: Book):
    summary = f"'{book.title}' by {book.author}, published in {book.year}, is a popular book loved by readers."
    return {
        "title": book.title,
        "author": book.author,
        "year": book.year,
        "summary": summary
    }
