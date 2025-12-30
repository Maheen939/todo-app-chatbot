---
sidebar_position: 3
title: Phase 2: Full-Stack Web App
---

# Phase 2: Full-Stack Web Application

Building on Phase 1, we now have a complete web application with authentication and database persistence.

## Architecture

```
Frontend (Next.js + Better Auth)
         ↓
    JWT Token
         ↓
Backend (FastAPI + JWT Verification)
         ↓
    SQLModel
         ↓
PostgreSQL (Neon)
```

## Features

### Authentication
- **JWT-based authentication** - Secure token-based sessions
- **Better Auth** - React authentication library
- **Token verification** - Backend validates all requests

### Database
- **Neon PostgreSQL** - Serverless PostgreSQL
- **SQLModel ORM** - Type-safe database operations
- **Table relationships** - Users ↔ Tasks

### Frontend
- **Next.js 14 App Router** - Modern React framework
- **Tailwind CSS** - Utility-first styling
- **Responsive design** - Works on all devices

## Backend Structure

```
backend/
├── main.py           # FastAPI app
├── models.py         # SQLModel models (User, Task)
├── database.py       # Database connection
├── auth.py           # JWT utilities
└── routes/
    ├── auth.py       # Authentication endpoints
    └── tasks.py      # Task CRUD endpoints
```

### Models

```python
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional, List

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True)
    hashed_password: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    title: str
    description: str = ""
    completed: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
```

### JWT Authentication

```python
# auth.py
import jwt
from datetime import datetime, timedelta

JWT_SECRET = "your-secret-key"
JWT_ALGORITHM = "HS256"

def create_token(user_id: str) -> str:
    expire = datetime.utcnow() + timedelta(days=7)
    payload = {"sub": user_id, "exp": expire}
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

def verify_token(token: str) -> dict:
    return jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Register new user |
| POST | `/api/auth/login` | Login and get token |
| GET | `/api/tasks` | List user's tasks |
| POST | `/api/tasks` | Create new task |
| PUT | `/api/tasks/{id}` | Update task |
| DELETE | `/api/tasks/{id}` | Delete task |

## Running Phase 2

```bash
# Backend
cd backend
uvicorn main:app --reload --port 8000

# Frontend (new terminal)
cd frontend
npm run dev
```

## Environment Variables

```env
# Backend
DATABASE_URL=postgresql://user:password@host/database
JWT_SECRET=your-secret-key

# Frontend
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Key Takeaways

Phase 2 introduces:
- Full-stack architecture
- User authentication and authorization
- Database persistence
- RESTful API design
- Modern frontend practices
