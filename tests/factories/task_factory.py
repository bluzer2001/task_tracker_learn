from src.models import Task
from src.database.models import TaskModel as AlchemyTask
import factory
import uuid

from tests.factories import UserFactory, UserAlchemyFactory
from tests.session_for_test import session_factory


class TaskFactory(factory.Factory):

    class Meta:
        model = Task

    name = factory.Faker("sentence")
    deadline = factory.Faker("date_time")
    is_closed = factory.Faker("boolean")
    tags = factory.Faker("pylist", allowed_types=[str])
    id_ = factory.Faker("uuid4")
    assignee_id = factory.LazyAttribute(lambda _: UserFactory().id_)
    is_deleted = factory.Faker("boolean")


class TaskAlchemyFactory(TaskFactory, factory.alchemy.SQLAlchemyModelFactory):

    class Meta:
        model = AlchemyTask
        sqlalchemy_session_factory = session_factory
        sqlalchemy_session_persistence = "commit"

    id_ = factory.LazyFunction(uuid.uuid4)
    assignee_id = factory.lazy_attribute(lambda _: UserAlchemyFactory().id_)



if __name__ == "__main__":
    task = TaskFactory()
    print(task)