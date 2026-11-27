import pytest
from starlette.testclient import TestClient

from database.sqllite import get_session
from src.database.models import Base
from tests.session_for_test import engine, session_factory

from src.repositories import UserAlchemyRepository, TaskAlchemyRepository
from src.service import TaskAssignmentService, EmailService
from src.api.app import app


@pytest.fixture(autouse=True, scope="session")
def setup_database():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield
    Base.metadata.drop_all(engine)


@pytest.fixture
def session():
    session = session_factory()
    try:
        yield session
    finally:
        session.rollback()
        session.close()


@pytest.fixture
def api_client():
    def get_session_override():
        session = session_factory()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_session] = get_session_override
    try:
        with TestClient(app) as client:
            yield client
    finally:
        app.dependency_overrides.clear()


@pytest.fixture
def user_repo(session):
    return UserAlchemyRepository(session)


@pytest.fixture
def task_repo(session):
    return TaskAlchemyRepository(session)


@pytest.fixture
def task_assignment_service(user_repo, task_repo):
    return TaskAssignmentService(task_repo, user_repo, email_service=EmailService())
