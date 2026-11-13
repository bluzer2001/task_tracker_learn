from fastapi.testclient import TestClient
from src.api.app import app
from tests.factories import TaskAlchemyFactory


def test_get_task(api_client):
    task = TaskAlchemyFactory()
    response = api_client.get(f"/tasks/{task.id_}")
    assert response.status_code == 200
    assert response.json() == {
        "id": task.id_,
        "name": task.name,
        "is_closed": task.is_closed,
        "assignee_id": task.assignee_id,
        "deadline": task.deadline,
        "tags": task.tags,
    }

