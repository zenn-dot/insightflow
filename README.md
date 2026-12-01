# InsightFlow API

A RESTful Project Management API built with Python and FastAPI.

## Features

- User registration and authentication
- JWT-based authorization
- Password hashing with Argon2
- Project management (CRUD)
- Task management (CRUD)
- User-based access control
- PostgreSQL database
- SQLAlchemy ORM
- Database migrations with Alembic
- Automated tests with Pytest

## Tech Stack

- Python 3.14
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- JWT
- Argon2
- Pytest
- Docker

## Project Structure

```text
app/
├── core/
├── models/
├── routers/
├── schemas/
├── database.py
└── main.py

migrations/
tests/
```

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd insightflow
```

Create virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure environment variables in `.env`.

Start the application:

```bash
uvicorn app.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

## Running Tests

```bash
pytest -v
```

## Author

Backend Development Portfolio Project
