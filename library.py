from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, model_validator

app = FastAPI(title="Library API")

# --------------------------------------------
# Model
# ---------------------------------------------


class BookCreate(BaseModel):
    title: str = Field(min_length=1)
    author: str = Field(min_length=1)
    publication_year: int | None = Field(default=None, ge=0)


class BookUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1)
    author: str | None = Field(default=None, min_length=1)
    publication_year: int | None = Field(default=None, ge=0)

    @model_validator(mode="after")
    def check_fields(self):
        for field in ("title", "author"):
            if field in self.model_fields_set and getattr(self, field) is None:
                raise ValueError(f"{field} can't be null")

        return self


class BookRead(BookCreate):
    id: int


# --------------------------------------------
# In-memory storage & Helper func
# --------------------------------------------


books: dict[int, BookRead] = {}
next_id = 1


def get_book_or_404(book_id: int):
    book = books.get(book_id)

    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Book not found"
        )

    return book


# --------------------------------------------
# API Endpoints
# --------------------------------------------


@app.get("/books", response_model=list[BookRead])
def get_books():
    return list(books.values())


@app.post("/books", response_model=BookRead, status_code=status.HTTP_201_CREATED)
def create_books(book: BookCreate):
    global next_id

    new_book = BookRead(id=next_id, **book.model_dump())

    books[next_id] = new_book
    next_id += 1

    return new_book


@app.get("/books/{book_id}", response_model=BookRead)
def get_book_by_id(book_id: int):
    return get_book_or_404(book_id)


@app.patch("/books/{book_id}", response_model=BookRead)
def update_book(book_id: int, update_data: BookUpdate):
    book = get_book_or_404(book_id)
    update_data = update_data.model_dump(exclude_unset=True)

    updated_book = BookRead(**{**book.model_dump(), **update_data})

    books[book_id] = updated_book

    return updated_book


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    get_book_or_404(book_id)
    del books[book_id]

    return {"message": "Book deleted successfully"}
