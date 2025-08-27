# FastAPI Login API

A minimal FastAPI project with JWT auth (access + refresh) and a protected `/me` endpoint. Includes Swagger docs at `/docs`.

## Tech Stack

- FastAPI + Uvicorn
- SQLAlchemy + SQLite (default)
- PyJWT, passlib[bcrypt]
- Pydantic v2

## Quick Start

> Windows PowerShell (with an already created venv at `C:\Users\pc\Desktop\venv`).  
> If your venv is elsewhere, activate it accordingly.

```powershell
# 1) Activate venv
C:\Users\pc\Desktop\venv\Scripts\activate

# 2) Go to project
cd C:\Users\pc\Desktop\fastapi-login

# 3) Install deps
python -m pip install --upgrade pip
python -m pip install fastapi "uvicorn[standard]" SQLAlchemy PyJWT "passlib[bcrypt]" email-validator python-multipart

# 4) Create .env (see below)
ni .env -ItemType File
# then open it and add SECRET_KEY etc.

# 5) Run
uvicorn app.main:app --reload
```
