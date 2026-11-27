import uuid
import pytest
from faker import Faker
from fastapi.encoders import jsonable_encoder

_faker = Faker()


def _generate_payload(
    name=None, is_closed=None, deadline=None, tags=None, assignee_id=None
):
    return {
        "name": name or _faker.sentence(),
        "is_closed": is_closed if is_closed is not None else _faker.boolean(),
        "deadline": deadline or _faker.date_time().strftime(format="%Y-%m-%dT%H:%M:%S"),
        "assignee_id": assignee_id or _faker.uuid4(),
        "tags": tags
        or [_faker.uuid4() for _ in range(_faker.random_int(min=0, max=6))],
    }


def test_create_success(api_client):
    payload = _generate_payload()
    response = api_client.post("/tasks", json=payload)
    assert response.status_code == 201
    data = response.json()
    task_id = data["id"]
    uuid.UUID(task_id)
    assert data == jsonable_encoder({"id": task_id, **payload})


@pytest.mark.parametrize(
    "payload, expected",
    [
        ({}, "name"),
        (_generate_payload(assignee_id=_faker.word()), "assignee_id"),
        (_generate_payload(name=_faker.random_int()), "name"),
        (_generate_payload(is_closed=_faker.word()), "is_closed"),
        (_generate_payload(deadline=_faker.word()), "deadline"),
        (_generate_payload(tags=_faker.word()), "tags"),
    ],
)
def test_payload_format_error(api_client, payload, expected):
    response = api_client.post("/tasks", json=payload)
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"][1] == expected
