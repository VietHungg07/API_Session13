from database import *
from models import *
from schemas import *
from UserService import *

from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/", status_code=status.HTTP_200_OK)
def home():
    return {
        "message": "Library API is running"
    }


@app.get("/books", response_model=list[BookResponse], status_code=status.HTTP_200_OK)
def get_books(db: Session = Depends(get_db)):
    return get_all_book(db)


@app.get("/books/{book_id}", response_model=BookResponse, status_code=status.HTTP_200_OK)
def get_detail(book_id: int, db: Session = Depends(get_db)):
    check = get_book(book_id, db)

    if check is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sách"
        )

    return check


@app.post("/books", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def add_book(book: BookCreate, db: Session = Depends(get_db)):
    return post_book(book, db)


@app.put("/books/{book_id}", response_model=BookResponse, status_code=status.HTTP_200_OK)
def update(book_id: int, book: BookCreate, db: Session = Depends(get_db)):
    check = update_book(book_id, book, db)

    if check is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sách"
        )

    return check


@app.delete("/books/{book_id}", status_code=status.HTTP_200_OK)
def delete(book_id: int, db: Session = Depends(get_db)):
    check = delete_book(book_id, db)

    if check is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sách"
        )

    return {
        "message": f"Đã xóa sách có ID {book_id}"
    }

@app.get("/books/search", response_model=list[BookResponse], status_code=status.HTTP_200_OK)
def search(keyword: str, db: Session = Depends(get_db)):
    return search_book(keyword, db)

@app.get("/books/sort", response_model=list[BookResponse], status_code=status.HTTP_200_OK)
def sort(order: str = "desc", db: Session = Depends(get_db)):
    return sort_book(order, db)