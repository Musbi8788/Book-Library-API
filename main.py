from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI(title="Book Library API")

class Book(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    author: str
    isbn: Optional[bool] = None 
    published_year: Optional[int] = Field(gt=1000, le=2029)
    is_available: bool |None = True


@app.get("/health")
async def get_health():
    return {"message": "API is Health"}
    


@app.post("/books", status_code=201)
async def create_book(book: Book):
    return {"message": "Book created successfully", "book": book}


@app.get("/books")
async def get_books():
    pass


@app.get("/books/{id}")
async def get_book_id(id: int, q:str | None = None):
    return {"message": f"Book with id {id} retrieved successfully", "query": q}

@app.patch("/books/{id}")
async def update_book(id: int):
    return {"message": f"Book with id {id} updated successfully"}

@app.delete("/books/{id}")
async def delete_book(id:int):
    return {"message": f"Book with id {id} deleted successfully"}
