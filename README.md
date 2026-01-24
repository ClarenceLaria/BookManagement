# Book Management System (Django)

A full-featured Book Management System built with **Django**, **Django REST Framework**, and **Jazzmin** for a modernized admin interface.  
The system supports CRUD operations for books, authors, categories, publishers, book copies, and loan management.

---

## Features

- Custom User model with roles (Admin, Librarian, Member)
- Book management (CRUD)
- Author management (Many-to-Many relationship with books)
- Publisher and Category classification
- Book copy tracking (Available, Borrowed, Lost, Damaged)
- Loan management system
- Django Admin enhanced with Jazzmin UI
- RESTful API using Django REST Framework
- Token Authentication support
- Secure, role-based access control

---

## Tech Stack

- Python 3.11+
- Django
- Django REST Framework
- Jazzmin (Admin UI)
- SQLite (default, configurable)
- Windows-compatible development setup

---

## Project Structure

  BookManagement/
  │
  ├── .venv/
  ├── manage.py
  ├── config/ # Project configuration
  │ ├── settings.py
  │ ├── urls.py
  │ └── ...
  │
  ├── book_app/ # Book-related models and APIs
  ├── users/ # Custom user model
  ├── loans/ # Loan system
  └── static/


---

## Installation Guide

### 1. Clone the Repository

```bash
git clone https://github.com/ClarenceLaria/BookManagement.git
cd BookManagement
```

---

### 2. Create Virtual Environment

```bash
python -m venv .venv
```
---

### 3. Activate Virtual Environment
  Windows (CMD):
```bash
.venv\Scripts\activate.bat
```
  Mac/Linux/Bash:
```bash
source .venv/bin/activate
```
---

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```
  If no requirements file exists:
```bash
pip install django djangorestframework django-jazzmin
```
---

## Database Setup
### Apply migrations:
```bash
python manage.py migrate
```
### Create superuser:
```bash
python manage.py createsuperuser
```

---

## Running the Development Server
```bash
python manage.py runserver
```
### Access:

Admin Panel:
  http://127.0.0.1:8000/admin/

API Root:
  http://127.0.0.1:8000/

## Core Models

- Book
- Author
- Category
- Publisher

### Relationships:
Book ↔ Author (Many-to-Many)
Book → Publisher (ForeignKey)
Book → Category (ForeignKey)

## Collaborators / Contributors

This project was developed as part of an academic collaboration. It represents a joint effort in applying software engineering principles, database design, and backend development using Django and Django REST Framework.

Contributors participated in system design, model implementation, API development, testing, and documentation. The project reflects collaborative learning, shared problem-solving, and practical application of classroom concepts in a real-world development environment.

All contributions were made strictly for educational purposes as part of coursework and academic development.

- SIT/B/01-55559/2022 - JOSEPH MANGA
- SIT/B/01-02287/2021 - CLARENCE LARIA
- SIT/B/01-02864/2022 - CALSON KIPROTICH TONUI
