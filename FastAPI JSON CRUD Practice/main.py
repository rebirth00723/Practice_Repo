from fastapi import FastAPI
from fastapi import HTTPException
from schema import BookOutput, BookInput
from db import load_book, save_book

books = load_book()

app = FastAPI(title="Book API")

@app.get("/")
def read_root() -> dict:
    return {"Hey": "Hello World"}

@app.get("/info")
def read_info() -> dict:
    return {"Hey": "amo api"}

@app.get("/api/FastAPI JSON CRUD Practice")
def get_books(year: int = None, id_: int|None = None )-> list:
    result = books
    if year:
        result = [book for book in result if book.year == year]
    if id_:
        result = [book for book in result if book.id_ == id_]
    return result

@app.get("/api/FastAPI JSON CRUD Practice/{id_}")
def get_books(id_: int )-> BookOutput:
    result =  [book for book in books if book.id_ == id_]
    if result:
        return result[0]
    raise HTTPException(status_code=404, detail=f"Book not found{id_}")


@app.post("/api/FastAPI JSON CRUD Practice")
def add_book(book: BookInput):
    inputBook = BookOutput( id_= len(books)+1,
                            **book.model_dump())
    books.append(inputBook)
    save_book(books)

@app.delete("/api/FastAPI JSON CRUD Practice/{id_}")
def del_book(id_: int):
    book = [book for book in books if book.id_ == id_]
    if book:
        books.remove(book[0])
        save_book(books)
        raise HTTPException(status_code=200, detail=f"Book have been delete{id_}")
    raise HTTPException(status_code=404, detail=f"Book not found{id_}")

@app.put("/api/FastAPI JSON CRUD Practice/{id_}")
def update_book(id_:int, new_book: BookInput) -> BookOutput:
    matches = [book for book in books if book.id_ == id_]
    if matches:
        book = matches[0]
        book.year = new_book.year
        book.title = new_book.title
        book.isbn = new_book.isbn
        book.author = new_book.author
        book.price = new_book.price
        book.english_title = new_book.english_title

        save_book(books)
        return book
    else:
        raise HTTPException(status_code=404, detail=f"Book not found{id_}")
