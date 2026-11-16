import uuid
import pytest
from faker import Faker
from fastapi.encoders import jsonable_encoder

_faker = Faker()


def _generate_payload():
    return {
        "name": _faker.sentence(),
        "is_closed": _faker.boolean(),
        "deadline": _faker.date_time().strftime(format="%Y-%m-%dT%H:%M:%S"),
        "assignee_id": _faker.uuid4(),
        "tags": [_faker.uuid4() for _ in range(_faker.random_int(min=0, max=6))],
    }

def test_create_success(api_client):
    payload = _generate_payload()
    response = api_client.post("/tasks", json=payload)
    assert response.status_code == 201
    data = response.json()
    task_id = data["id"]
    uuid.UUID(task_id)
    assert data == jsonable_encoder({
        "id": task_id,
        **payload
    })

@pytest.mark.parametrize(
    "payload, expected",
    [
        ({}, _generate_payload()),
    ],
)
def test_payload_format_error(api_client, payload, expected):
    response = api_client.post("/tasks", json=payload)
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ['body', 'name']