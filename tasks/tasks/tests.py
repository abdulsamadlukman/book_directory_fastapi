from fastapi import FastAPI, Response
from typing import Optional

app = FastAPI()

@app.get('/')
def welcome():
    return{"msg": "welcome to Dritti Books"}

@app.get('/health')
def health():
    return{"status": "working"}

@app.get('/books')
def health():
    books = {
    1: {"title": "Things Fall Apart", "author": "Chinua Achebe", "price": 15.99},
    2: {"title": "Half of a Yellow Sun", "author": "Chimamanda Ngozi Adichie", "price": 18.50},
    3: {"title": "The Secret Lives of Baba Segi's Wives", "author": "Lola Shoneyin", "price": 14.00},
    4: {"title": "Atomic Habits", "author": "James Clear", "price": 21.00},
    5: {"title": "Clean Code", "author": "Robert C. Martin", "price": 35.99},
    6: {"title": "Dune", "author": "Frank Herbert", "price": 19.99},
    7: {"title": "1984", "author": "George Orwell", "price": 12.99},
    8: {"title": "The Alchemist", "author": "Paulo Coelho", "price": 13.50},
    9: {"title": "Stay with Me", "author": "Ayobami Adebayo", "price": 16.00},
    10: {"title": "The Pragmatic Programmer", "author": "Andrew Hunt", "price": 39.99}
    }
    return books


books = {
    1: {"title": "Things Fall Apart", "author": "Chinua Achebe", "price": 15.99},
    2: {"title": "Half of a Yellow Sun", "author": "Chimamanda Ngozi Adichie", "price": 18.50},
    3: {"title": "The Secret Lives of Baba Segi's Wives", "author": "Lola Shoneyin", "price": 14.00},
    4: {"title": "Atomic Habits", "author": "James Clear", "price": 21.00},
    5: {"title": "Clean Code", "author": "Robert C. Martin", "price": 35.99},
    6: {"title": "Dune", "author": "Frank Herbert", "price": 19.99},
    7: {"title": "1984", "author": "George Orwell", "price": 12.99},
    8: {"title": "The Alchemist", "author": "Paulo Coelho", "price": 13.50},
    9: {"title": "Stay with Me", "author": "Ayobami Adebayo", "price": 16.00},
    10: {"title": "The Pragmatic Programmer", "author": "Andrew Hunt", "price": 39.99}
    }

@app.get('/books/{book_title}')
def health(book_title: Optional[str] = None):
    for book in books.values():
        if (book_title.title() == book['title']):
            return book
    return books


