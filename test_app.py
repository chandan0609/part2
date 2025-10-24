import pytest
import json
from app import app   # assuming your Flask API is defined in app.py


@pytest.fixture
def client():
    """Fixture to provide Flask test client"""
    app.testing = True
    return app.test_client()


@pytest.fixture
def employee(client):
    """Fixture to create a sample employee before tests"""
    employee_data = {
        "name": "John",
        "role": "Lead",
        "salary": 80000
    }
    response = client.post(
        "/employees/",
        data=json.dumps(employee_data),
        content_type="application/json"
    )
    return json.loads(response.data)  # return the created employee dict


def test_create_employee(client):
    """Test creating a new employee"""
    new_employee = {
        "name": "Alice",
        "role": "Developer",
        "salary": 75000
    }
    response = client.post(
        "/employees/",
        data=json.dumps(new_employee),
        content_type="application/json"
    )
    data = json.loads(response.data)

    assert response.status_code == 201
    assert data["name"] == "Alice"


def test_get_employee_list(client, employee):
    """Test retrieving list of employees"""
    response = client.get("/employees/")
    data = json.loads(response.data)

    assert response.status_code == 200
    assert any(emp["id"] == employee["id"] for emp in data)


def test_get_employee_by_id(client, employee):
    """Test retrieving employee by ID"""
    response = client.get(f"/employees/{employee['id']}/")
    data = json.loads(response.data)

    assert response.status_code == 200
    assert data["name"] == "John"
    assert data["role"] == "Lead"


def test_update_employee(client, employee):
    """Test updating employee role and salary"""
    updated_data = {
        "name": "John",
        "role": "Senior Lead",
        "salary": 90000
    }
    response = client.put(
        f"/employees/{employee['id']}/",
        data=json.dumps(updated_data),
        content_type="application/json"
    )
    data = json.loads(response.data)

    assert response.status_code == 200
    assert data["role"] == "Senior Lead"
    assert data["salary"] == 90000


def test_delete_employee(client, employee):
    """Test deleting employee"""
    response = client.delete(f"/employees/{employee['id']}/")

    assert response.status_code == 204

    # Verify employee is deleted
    get_response = client.get(f"/employees/{employee['id']}/")
    assert get_response.status_code == 404
