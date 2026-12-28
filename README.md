# TaskFlow-API

This is my graduation project, a simple task management API.

I built it with FastAPI to practice backend, auth and roles.

Features:
- Login
- Create / list tasks
- Admin can delete any task, normal user can only see his tasks
- Tests with pytest

To run:
pip install -r requirements.txt
uvicorn main:app --reload