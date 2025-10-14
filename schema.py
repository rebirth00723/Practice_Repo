from pydantic import BaseModel



class BookInput(BaseModel):
    title: str
    english_title: str
    isbn: str
    author: str
    year: int
    price: float

    model_config = {
        "json_schema_extra" : {
            "examples" : [
                {
                    "title": "\u5fae\u5875\u6cd5\u5247",
                    "english_title": "Faint Coordinate",
                    "isbn": "9784680715454",
                    "author": "Asha Zhang",
                    "year": 2015,
                    "price": 10.11,
                }
            ]
        }
    }

class BookOutput(BookInput):
    id_: int
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id_": 1,
                    "title": "\u5fae\u5875\u6cd5\u5247",
                    "english_title": "Faint Coordinate",
                    "isbn": "9784680715454",
                    "author": "Asha Zhang",
                    "year": 2015,
                    "price": 10.11,
                }
            ]
        }
    }