from fastapi import FastAPI

app = FastAPI(title="Bookshop API", version="0.1.0")

BOOKS = [
    {"id": 1, "title": "Dune", "year": 1965},
    {"id": 2, "title": "Neuromancer", "year": 1984},
]


@app.get("/books")
def list_books():
    return BOOKS


@app.get("/books/count")
def count_books():
    return {"count": len(BOOKS)}