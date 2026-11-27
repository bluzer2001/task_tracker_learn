from .base import Mapper
from src.models import Task, User
from src.database.models import TaskModel, UserModel

TaskMapper = Mapper(
    TaskModel, Task, ("id_", "name", "is_closed", "deadline", "tags", "assignee_id")
)
UserMapper = Mapper(
    UserModel, User, ("id_", "name", "is_blocked", "email", "password_hash")
)
