from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_login():
    r = client.post("/login", data={"username": "admin@test.com", "password": "123456"})
    assert r.status_code == 200

def test_add_task():
    login = client.post("/login", data={"username": "user@test.com", "password": "123456"})
    token = login.json()["access_token"]
    r = client.post("/tasks", json={"title": "test task"}, headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 200