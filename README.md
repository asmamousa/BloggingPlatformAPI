# BloggingPlatformAPI

A RESTful blogging platform API built using Django and Django REST Framework (DRF). This project implements full CRUD operations for blog posts with support for searching and filtering.

## Project Overview

This project is built as part of an assignment outlined in the Roadmap.sh project: [Blogging Platform API](https://roadmap.sh/projects/blogging-platform-api). The goal is to create a fully functional API backend that allows users to manage blog posts with standard RESTful endpoints.

## Features

- Create, Read, Update, Delete (CRUD) operations for blog posts.
- Filtering and search capabilities:
  - Search by term across title, content, and category.
- Uses Django ORM for database operations.
- Built with Django REST Framework for serialization and API handling.
- SQLite database.

## API Endpoints

### Posts Collection

- **GET** `/posts/` - Retrieve all blog posts.
- **POST** `/posts/` - Create a new blog post.
- **GET** `/posts/?term=search_term` - Search posts by title, content, or category.

### Post Detail

- **GET** `/posts/<post_id>/` - Retrieve a single post.
- **PUT** `/posts/<post_id>/` - Update a post (full update; all fields required).
- **DELETE** `/posts/<post_id>/` - Delete a post.

## Installation & Setup

1. Clone the repository:
```bash
git clone https://github.com/asmamousa/BloggingPlatformAPI.git
cd BloggingPlatformAPI
```

2. Create a virtual environment and activate it:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Apply migrations:
```bash
python manage.py migrate
```

5. Run the development server:
```bash
python manage.py runserver
```

6. Test API endpoints using Postman, curl, or DRF browsable API.


