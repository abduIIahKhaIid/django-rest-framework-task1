# Bookstore API - Django REST Framework

A comprehensive Django REST Framework project demonstrating best practices in API development, including function-based views, class-based views, generic views, viewsets, model relationships, and advanced serialization techniques.

## Project Overview

This is a **Bookstore Management API** built with Django and Django REST Framework. It provides RESTful endpoints for managing books, authors, and genres with full CRUD operations and various view implementations for learning and comparison purposes.

## Features

- **Multiple View Implementations**: Function-based views, class-based views (APIView), generic views, and viewsets
- **Model Relationships**: Foreign keys and many-to-many relationships between Books, Authors, and Genres
- **Advanced Serialization**: Standard serializers and hyperlinked serializers for API responses
- **RESTful API Endpoints**: Complete CRUD operations for all resources
- **Database Models**:
  - **Author**: Name, biography, and date of birth
  - **Book**: Title, author (FK), genres (M2M), and publication date
  - **Genre**: Name and category classification

## Project Structure

```
bookstore/
├── db.sqlite3
├── manage.py
├── bookstore/              # Main Django configuration
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── books/                  # Books application
    ├── models.py           # Book, Author, Genre models
    ├── admin.py
    ├── tests.py
    └── api/
        ├── views.py        # API views and viewsets
        ├── serializers.py  # Model serializers
        └── urls.py         # API URL routing
```

## Installation

### Prerequisites
- Python 3.8+
- pip

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd django-rest-framework-task1
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Apply migrations:
```bash
cd bookstore
python manage.py migrate
```

4. Create a superuser (optional):
```bash
python manage.py createsuperuser
```

5. Run the development server:
```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`

## API Endpoints

### Books
- `GET /api/books/` - List all books (function-based view)
- `GET /api/books-api/` - List all books (class-based APIView)
- `POST /api/books-api/` - Create a new book
- `GET /api/books-generic/` - List all books (generic view)
- `POST /api/books-generic/` - Create a new book
- `GET /api/books-generic/<id>/` - Retrieve book details
- `PUT /api/books-generic/<id>/` - Update a book
- `DELETE /api/books-generic/<id>/` - Delete a book
- `GET /api/books-viewset/` - List all books (viewset)

### Authors
- `GET /api/authors/` - List all authors
- `POST /api/authors/` - Create a new author
- `GET /api/authors/<id>/` - Retrieve author details
- `PUT /api/authors/<id>/` - Update an author
- `DELETE /api/authors/<id>/` - Delete an author

### Genres
- `GET /api/genres/` - List all genres
- `POST /api/genres/` - Create a new genre

## Technologies Used

- **Django**: Web framework
- **Django REST Framework**: API framework
- **SQLite**: Database
- **Python**: Programming language

## Dependencies

```
Django==6.0.1
djangorestframework==3.16.1
asgiref==3.11.0
sqlparse==0.5.5
```

## Learning Objectives

This project demonstrates:
- Setting up a Django REST Framework project from scratch
- Implementing different view types (FBV, CBV, generics, viewsets)
- Creating and customizing serializers
- Managing model relationships (ForeignKey, ManyToMany)
- Building RESTful API endpoints
- Handling request/response validation and error handling

## License

This project is open source and available for educational purposes.
