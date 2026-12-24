# Library API

A small library management API built with **FastAPI**. The project uses in-memory storage and does not require a database.

## Features

- List all books.
- Add a new book.
- Get one book with id.
- Partially update a book with id.
- Delete a book with id.

## Book fields

| Field              | Type          | Required                |
| ------------------ | ------------- | ----------------------- |
| `id`               | int           | Generated automatically |
| `title`            | str           | Yes                     |
| `author`           | str           | Yes                     |
| `publication_year` | int or `null` | No                      |

## Requirements

- Packages listed in `requirements.txt`

## Installation

1. Open a terminal in the project directory.
2. Install the dependencies :

   ```bash
   pip install -r requirements.txt
   ```

3. Run the application :

   ```bash
   uvicorn library:app --reload
   ```

- API : `http://127.0.0.1:8000`
- Swagger UI : `http://127.0.0.1:8000/docs`
- ReDoc : `http://127.0.0.1:8000/redoc`

## API endpoints

| Method   | Endpoint      | Description             |
| -------- | ------------- | ----------------------- |
| `GET`    | `/books`      | Get all books           |
| `POST`   | `/books`      | Create a book           |
| `GET`    | `/books/{id}` | Get a book by ID        |
| `PATCH`  | `/books/{id}` | Partially update a book |
| `DELETE` | `/books/{id}` | Delete a book           |

### Create a book

Send a `POST` request to `/books` with a JSON body such as :

```json
{
  "title": "The Little Prince",
  "author": "Antoine de Saint-Exupery",
  "publication_year": 1943
}
```

The API generates the `id` automatically and returns the created book.

### Partially update a book

Send a `PATCH` request to `/books/{id}` with only the fields you want to change. For example :

```json
{
  "publication_year": 1944
}
```

Fields that aren't included in the request remain unchanged.

## Storage note

**All books are removed when the application stops or restarts.**
