from sqlalchemy.orm import Session
from models import Book
from schemas import BookCreate


def get_all_book(db: Session):
    return db.query(Book).all()


def get_book(book_id: int, db: Session):
    return db.query(Book).filter(Book.id == book_id).first()


def post_book(book: BookCreate, db: Session):
    new_book = Book(
        title=book.title,
        author=book.author,
        category=book.category
    )

    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return new_book


def update_book(book_id: int, book: BookCreate, db: Session):
    check = db.query(Book).filter(Book.id == book_id).first()

    if check is None:
        return None

    check.title = book.title
    check.author = book.author
    check.category = book.category

    db.commit()
    db.refresh(check)

    return check


def delete_book(book_id: int, db: Session):
    check = db.query(Book).filter(Book.id == book_id).first()

    if check is None:
        return None

    db.delete(check)
    db.commit()

    return check


def search_book(keyword: str, db: Session):
    return db.query(Book).filter(
        Book.title.like(f"%{keyword}%")
    ).all()


def sort_book(order: str, db: Session):

    if order == "asc":
        return db.query(Book).order_by(Book.category.asc()).all()

    return db.query(Book).order_by(Book.category.desc()).all()