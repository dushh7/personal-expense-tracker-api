# 💰 Personal Expense Tracker API

Production-style **Personal Expense Tracker REST API** built using **FastAPI**, **Python**, **SQLite**, and **SQLAlchemy ORM**.

This project demonstrates modern backend development practices including:

- REST API Development
- CRUD Operations
- Database Integration
- Validation
- Error Handling
- Logging
- Environment Configuration
- API Documentation
- Testing
- Deployment Ready Architecture

---

# 📌 Project Overview

Managing personal expenses manually becomes difficult over time.

This API allows users to:

- Add expenses
- View expenses
- Update expenses
- Delete expenses
- Track spending
- Analyze expenses
- Store data permanently

---

# 🚀 Features

## Expense Management

- Add Expense
- Get All Expenses
- Get Expense by ID
- Update Expense
- Delete Expense

## Analytics

- Highest Expense
- Expense Summary
- Filter by Category

## Professional Features

- FastAPI Documentation
- SQLAlchemy ORM
- SQLite Database
- Validation using Pydantic
- Logging
- Exception Handling
- Environment Variables
- Modular Folder Structure

---

# 🧰 Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| Framework | FastAPI |
| Database | SQLite |
| ORM | SQLAlchemy |
| Validation | Pydantic |
| Migration | Alembic |
| Server | Uvicorn |
| Testing | Pytest |
| API Testing | Postman |
| Version Control | Git |
| Repository | GitHub |
| IDE | VS Code |

---

# 🏗 Architecture

```text
Client
 │
 ▼
FastAPI Application
 │
 ▼
Routers
 │
 ▼
Schemas (Validation)
 │
 ▼
Database Layer
 │
 ▼
SQLite Database
```

---

# 📂 Project Structure

```text
expense_tracker/
│
├── app/
│   │
│   ├── config/
│   │   └── settings.py
│   │
│   ├── models/
│   │   └── expense.py
│   │
│   ├── schemas/
│   │   └── expense.py
│   │
│   ├── routers/
│   │   └── expense.py
│   │
│   ├── utils/
│   │   ├── logger.py
│   │   └── exceptions.py
│   │
│   ├── database.py
│   └── main.py
│
├── logs/
│   └── app.log
│
├── tests/
│
├── .env
├── .gitignore
├── requirements.txt
├── README.md
└── expense_tracker.db
```

---

# ⚙ Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/personal-expense-tracker-api.git
```

Enter Project:

```bash
cd personal-expense-tracker-api
```

---

## Create Virtual Environment

Windows:

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔧 Environment Variables

Create `.env`

```env
APP_NAME=Personal Expense Tracker API
APP_VERSION=1.0.0
DEBUG=True

DATABASE_URL=sqlite:///./expense_tracker.db

LOG_LEVEL=INFO
```

---

# ▶ Run Application

```bash
uvicorn app.main:app --reload
```

Server:

```text
http://127.0.0.1:8000
```

Swagger:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

---

# 📘 API Endpoints

## Root

### GET /

Response:

```json
{
  "message": "Welcome to Personal Expense Tracker API",
  "status": "running"
}
```

---

## Health

### GET /health

```json
{
  "server_status": "healthy",
  "application": "expense_tracker"
}
```

---

## Create Expense

### POST /expenses

Request:

```json
{
  "title": "Lunch",
  "category": "Food",
  "amount": 250,
  "description": "Office lunch"
}
```

Response:

```json
{
  "id": 1,
  "title": "Lunch",
  "category": "Food",
  "amount": 250
}
```

---

## Get All Expenses

### GET /expenses

Response:

```json
[
  {
    "id": 1,
    "title": "Lunch"
  }
]
```

---

## Get Expense by ID

### GET /expenses/{id}

---

## Update Expense

### PUT /expenses/{id}

Request:

```json
{
  "amount": 500
}
```

---

## Delete Expense

### DELETE /expenses/{id}

Response:

```json
{
  "message": "Expense deleted successfully"
}
```

---

## Highest Expense

### GET /expenses/highest

---

## Filter Category

### GET /expenses/category/{category}

---

## Expense Summary

### GET /expenses/summary

```json
{
  "total_expense": 870,
  "expense_count": 3,
  "average_expense": 290
}
```

---

# 🗄 Database

Database:

```text
SQLite
```

Table:

```text
expenses
```

Columns:

| Column | Type |
|--------|------|
| id | Integer |
| title | String |
| category | String |
| amount | Float |
| description | String |
| created_at | DateTime |

---

# 📄 Logging

Logs stored at:

```text
logs/app.log
```

Example:

```text
INFO | Expense Tracker API Started
GET /expenses
POST /expenses
```

---

# 🧪 Testing

Run Tests:

```bash
pytest
```

Run Coverage:

```bash
pytest --cov
```

---

# 🔒 Validation

Implemented using:

```text
Pydantic
```

Validation Includes:

- Required fields
- Data type checks
- Positive amount validation
- API error responses

---

# 🚨 Error Handling

Example:

```json
{
  "detail": "Expense not found"
}
```

---


# 🌍 Deployment

Recommended Platform:

```text
Render
```

Deployment Flow:

```text
GitHub
 ↓
Render
 ↓
Build
 ↓
Deploy
 ↓
Public URL
```

---

# 📚 Concepts Learned

- Backend Development
- REST API
- HTTP Methods
- JSON
- FastAPI
- SQLAlchemy
- SQLite
- ORM
- Validation
- CRUD
- Logging
- Deployment

---

# 🔮 Future Improvements

- JWT Authentication
- PostgreSQL
- Docker
- Redis
- User Accounts
- Dashboard
- Reports
- Charts

---

# 👨‍💻 Author

**Dushyan S**

Python Developer • FastAPI • Backend Development

---

# ⭐ Support

If you found this project useful:

- Star the repository
- Fork the project
- Share feedback

---

## Thank You 🚀
Built using Python + FastAPI