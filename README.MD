# Task Management API

A powerful API for managing projects, tasks, and comments, built with **Django Rest Framework**.

---

## Features

- 🔐 Secure authentication with JWT
- 📝 User registration and login
- 📂 Project management (CRUD)
- ✅ Task management with status (TODO, DOING, DONE)
- 🏷️ Task prioritization (LOW, MEDIUM, HIGH)
- 💬 Comment system for each task
- 🔍 Advanced search and filtering
- 📖 Interactive Swagger documentation
- 🛡️ Object-level permissions (only owners can edit/delete)

---

## Technologies

- Python 3.14
- Django 5.0
- Django Rest Framework 3.15
- Simple JWT (Authentication)
- drf-spectacular (Swagger Documentation)
- django-filter (Advanced Filtering)

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/task-management-api.git
cd task-management-api
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run migrations

```bash
python manage.py migrate
```

### 5. Create a superuser

```bash
python manage.py createsuperuser
```

### 6. Run the server

```bash
python manage.py runserver
```

---

## API Documentation

After running the server, you can access the interactive documentation at:

- **Swagger UI:** [http://127.0.0.1:8000/api/swagger/](http://127.0.0.1:8000/api/swagger/)
- **ReDoc:** [http://127.0.0.1:8000/api/redoc/](http://127.0.0.1:8000/api/redoc/)

---

## Example Requests

### 1. User Registration

```http
POST /api/register/
Content-Type: application/json

{
    "username": "johndoe",
    "email": "johndoe@example.com",
    "password": "password123"
}
```

**Response:**

```json
{
    "id": 1,
    "username": "johndoe",
    "email": "johndoe@example.com"
}
```

---

### 2. Login (Get Token)

```http
POST /api/token/
Content-Type: application/json

{
    "username": "johndoe",
    "password": "password123"
}
```

**Response:**

```json
{
    "refresh": "eyJhbGciOiJIUzI1NiIs...",
    "access": "eyJhbGciOiJIUzI1NiIs..."
}
```

---

### 3. Create a New Project

```http
POST /api/projects/
Authorization: Bearer your_access_token
Content-Type: application/json

{
    "name": "New Project",
    "description": "Project description"
}
```

**Response:**

```json
{
    "id": 1,
    "name": "New Project",
    "description": "Project description",
    "created_at": "2026-06-23T10:00:00Z",
    "created_by": 1
}
```

---


## Permissions

| User | Permission |
|------|------------|
| **Regular User** | Can only edit/delete their own projects, tasks, and comments |
| **Regular User** | Can view (GET) all items |
| **Admin** | Full access to everything |

---

## Project Structure

```
task-management-api/
├── API/                    # Main project settings
│   ├── settings.py
│   └── urls.py
├── tasks/                  # Main app
│   ├── models.py
│   ├── api_views.py
│   ├── serializers.py
│   ├── permissions.py
│   ├── urls.py
│   └── admin.py
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Author

- **Your Name** - [GitHub](https://github.com/iamirrd)
- **Email:** amirkakavand82@gmail.com

---

