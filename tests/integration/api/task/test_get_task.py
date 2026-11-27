import uuid

from tests.factories import TaskAlchemyFactory
from fastapi.encoders import jsonable_encoder


def test_task_found(api_client):
    task = TaskAlchemyFactory()
    response = api_client.get(f"/tasks/{task.id_}")
    assert response.status_code == 200
    assert response.json() == jsonable_encoder(
        {
            "id": task.id_,
            "name": task.name,
            "is_closed": task.is_closed,
            "tags": task.tags,
            "deadline": task.deadline,
            "assignee_id": task.assignee_id,
        }
    )


def test_task_not_exists_404(api_client):
    task_id = uuid.uuid4()
    response = api_client.get(f"/tasks/{task_id}")
    assert response.status_code == 404
    assert response.json() == {"detail": f"Нет объекта TaskModel с id = {task_id}"}


def test_deleted_task_404(api_client):
    task = TaskAlchemyFactory(is_deleted=True)
    response = api_client.get(f"/tasks/{task.id_}")
    assert response.status_code == 404
    assert response.json() == {"detail": f"Нет объекта TaskModel с id = {task.id_}"}


def test_id_format_error(api_client):
    response = api_client.get(f"/tasks/123")
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["path", "task_id"]
