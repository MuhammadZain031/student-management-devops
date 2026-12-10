import os
import tempfile

import pytest

from app import create_app


@pytest.fixture
def app(tmp_path):
    database = tmp_path / "test.db"
    application = create_app({"TESTING": True, "DATABASE": str(database), "SECRET_KEY": "test"})
    yield application


@pytest.fixture
def client(app):
    return app.test_client()


def add_student(client, roll="BU-001", email="student@example.com", name="Ali Khan"):
    return client.post("/students/add", data={
        "full_name": name,
        "roll_number": roll,
        "email": email,
        "department": "Software Engineering",
        "semester": "7",
    }, follow_redirects=True)


def test_homepage(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Student Dashboard" in response.data


def test_add_student(client):
    response = add_student(client)
    assert response.status_code == 200
    assert b"Ali Khan" in response.data
    assert b"Student added successfully" in response.data


def test_view_students(client):
    add_student(client)
    response = client.get("/")
    assert b"BU-001" in response.data
    assert b"student@example.com" in response.data


def test_update_student(client):
    add_student(client)
    response = client.post("/students/1/edit", data={
        "full_name": "Ali Updated",
        "roll_number": "BU-001",
        "email": "updated@example.com",
        "department": "Computer Science",
        "semester": "8",
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Ali Updated" in response.data
    assert b"Student updated successfully" in response.data


def test_delete_student(client):
    add_student(client)
    response = client.post("/students/1/delete", follow_redirects=True)
    assert response.status_code == 200
    assert b"Student deleted successfully" in response.data
    assert b"Ali Khan" not in response.data


def test_duplicate_roll_number(client):
    add_student(client)
    response = add_student(client, roll="BU-001", email="other@example.com")
    assert b"Roll number or email already exists" in response.data


def test_duplicate_email(client):
    add_student(client)
    response = add_student(client, roll="BU-002", email="student@example.com")
    assert b"Roll number or email already exists" in response.data


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"
