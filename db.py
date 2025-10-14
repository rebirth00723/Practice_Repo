import json
from schema import BookOutput, BookInput

DATABASE_URL = "postgresql+psycopg2://user:password@localhost:5432/mydb"
def load_book() -> list:
    with open("./books.json") as f:
       bks = json.load(f)
       return [BookOutput(**book) for book in bks]


def save_book(books: list[BookInput]):
    with open("./books.json", "w") as f:
        json.dump([book.model_dump() for book in books], f, indent=4)