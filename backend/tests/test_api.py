import pytest
import sys
import os

# tell Python where to find models.py and app.py
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

# use a temporary database just for tests
import models
models.DB = ":memory:"

# create the tables in the test database
con = models.get_connection()
con.executescript("""
    CREATE TABLE IF NOT EXISTS tasks (
        id         INTEGER PRIMARY KEY AUTOINCREMENT,
        title      TEXT NOT NULL,
        done       INTEGER NOT NULL DEFAULT 0,
        priority   TEXT NOT NULL DEFAULT 'medium',
        created_at TEXT NOT NULL DEFAULT (datetime('now'))
    );
""")
con.close()

import app as my_app

@pytest.fixture
def client():
    my_app.app.config["TESTING"] = True
    with my_app.app.test_client() as c:
        yield c
    # clean up tasks after each test
    con = models.get_connection()
    con.execute("DELETE FROM tasks")
    con.commit()
    con.close()

def test_get_empty_tasks(client):
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.get_json() == []

def test_add_task(client):
    response = client.post("/tasks", json={"title": "Buy milk"})
    assert response.status_code == 201
    data = response.get_json()
    assert data["title"] == "Buy milk"
    assert data["done"] == 0

def test_add_task_with_priority(client):
    response = client.post("/tasks", json={"title": "Fix bug", "priority": "high"})
    assert response.status_code == 201
    assert response.get_json()["priority"] == "high"

def test_empty_title_not_allowed(client):
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 400

def test_bad_priority_not_allowed(client):
    response = client.post("/tasks", json={"title": "Test", "priority": "critical"})
    assert response.status_code == 400

def test_toggle_task(client):
    task = client.post("/tasks", json={"title": "Test task"}).get_json()
    response = client.patch(f"/tasks/{task['id']}")
    assert response.status_code == 200
    assert response.get_json()["done"] == 1

def test_delete_task(client):
    task = client.post("/tasks", json={"title": "Delete me"}).get_json()
    response = client.delete(f"/tasks/{task['id']}")
    assert response.status_code == 204

def test_toggle_missing_task(client):
    response = client.patch("/tasks/9999")
    assert response.status_code == 404

def test_delete_missing_task(client):
    response = client.delete("/tasks/9999")
    assert response.status_code == 404