# 📚 Library Borrowing and Inventory System

A web-based Library Borrowing and Inventory Management System developed using Django and Django REST Framework. The system enables librarians to manage books, members, borrowing transactions, and provides REST APIs for external integration.

---

## 📖 Project Description

This application was developed as part of the Cloud Computing and Web Programming course.

The system allows library staff to:

- Manage books
- Register library members
- Borrow books
- Return books
- Track overdue books
- Monitor book availability
- Search books and members
- Access REST APIs

---

## ✨ Features

### Book Management
- Add new books
- Edit book details
- Delete books
- Upload book cover images
- Search books
- Pagination

### Member Management
- Register members
- Update member information
- Delete members
- Search members
- Pagination

### Borrow Record Management
- Borrow books
- Return books
- Automatically calculate overdue days
- Borrow status tracking
- Search borrow records
- Pagination

### Dashboard
- Total books
- Total members
- Available books
- Borrowed books
- Overdue books

### REST API
- Book API
- Member API
- Borrow Record API
- Currently Borrowed Books API
- Filtering
- Searching
- Ordering
- Pagination

---

# 🛠 Technologies Used

- Python 3
- Django 5/6
- Django REST Framework
- MySQL
- Bootstrap 5
- HTML5
- CSS3
- JavaScript
- Git
- GitHub

---

# 📂 Project Structure

```
LibraryProject/
│
├── library_app/
│   ├── templates/
│   ├── migrations/
│   ├── api_views.py
│   ├── api_urls.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── models.py
│
├── library_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── book_covers/
├── requirements.txt
├── manage.py
└── README.md
```

---

# ⚙ Installation

## Clone Repository

```bash
git clone https://github.com/irachany/LibraryBorrowingAndInventorySystem.git
```

Move into the project

```bash
cd LibraryBorrowingAndInventorySystem
```

Create virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Linux

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Configure MySQL database in

```
library_project/settings.py
```

Run migrations

```bash
python manage.py migrate
```

Start server

```bash
python manage.py runserver
```

---

# 🌐 REST API Endpoints

## Books

```
GET     /api/books/
POST    /api/books/
```

## Members

```
GET     /api/members/
POST    /api/members/
```

## Borrow Records

```
GET     /api/borrow-records/
POST    /api/borrow-records/
```

## Currently Borrowed Books

```
GET /api/books/currently-borrowed/
```

---

# 🔍 API Features

- Search
- Filtering
- Ordering
- Pagination

Example

```
/api/books/?search=django

/api/books/?ordering=title

/api/books/?page=2
```

---

# 📸 Screenshots

- Dashboard
- Books Module
- Members Module
- Borrow Records Module
- Django REST API

---

# 👩‍💻 Author

**Chantal Iradukunda**

Cloud Computing and Web Programming Project

---

# 📄 License

This project was developed for academic purposes.