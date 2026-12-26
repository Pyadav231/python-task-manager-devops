import pytest
from fastapi.testclient import TestClient
from app.main import create_app


@pytest.fixture
def client(tmp_path):
    application = create_app(str(tmp_path / "test.db"))
    with TestClient(application) as test_client:
        yield test_client


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_and_list_task(client):
    created = client.post("/tasks", json={"title": "Learn Docker", "description": "Build an image"})
    assert created.status_code == 201
    task = created.json()
    assert task["title"] == "Learn Docker"
    assert task["completed"] == 0

    listed = client.get("/tasks")
    assert listed.status_code == 200
    assert len(listed.json()) == 1


def test_update_task(client):
    task = client.post("/tasks", json={"title": "Learn CI/CD"}).json()
    response = client.patch(f"/tasks/{task['id']}", json={"completed": True})
    assert response.status_code == 200
    assert response.json()["completed"] == 1


def test_delete_task(client):
    task = client.post("/tasks", json={"title": "Temporary task"}).json()
    response = client.delete(f"/tasks/{task['id']}")
    assert response.status_code == 204
    assert client.get(f"/tasks/{task['id']}").status_code == 404


def test_missing_task_returns_404(client):
    assert client.get("/tasks/999").status_code == 404


def test_invalid_task_is_rejected(client):
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422
