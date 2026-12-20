# BookNest — Library Management System

A beginner-friendly full-stack Library Management System built with Python and Django.

## Features
- User registration, login and logout
- Book catalogue with search
- Book categories
- Borrow and return workflow
- Availability tracking
- Loan history and late fine calculation (₹5/day)
- Django admin for managing books, categories and loans

## Requirements
- Python 3.10+
- pip
- VS Code (recommended)

## Setup (Windows)
```bash
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open:
- Website: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

Add categories first in Django Admin, then add books and set total/available copies.

## Main database tables
- Category: name
- Book: title, author, ISBN, category, total_copies, available_copies
- User: Django's built-in user model
- Loan: book, borrower, issued_on, due_on, returned_on, status

## Project workflow
Register/Login → Browse/Search Books → View Details → Borrow → Loan saved → Availability reduced → Return → Availability restored → Fine calculated if late.

## Notes
- SQLite is configured for easy local development. It can be changed to MySQL/PostgreSQL for deployment.
- The admin panel is used by the librarian to manage catalogue data.
- This is an educational starter project. Before production, add role-based permissions, stronger validation, audit logging, tests, and deployment security.
