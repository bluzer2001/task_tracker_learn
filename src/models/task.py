__all__ = ("Task", )

from dataclasses import dataclass, field, fields
from datetime import datetime
import uuid
from .user import User
from .mixins import UpdateMixin

# from .tag import Tag


@dataclass
class Task(UpdateMixin):
    name: str
    deadline: datetime | None = None
    is_closed: bool = False
    id_: uuid.UUID = field(default_factory=uuid.uuid4)
    tags: list[uuid.UUID] = field(default_factory=list)
    assignee_id: uuid.UUID | None = None
    is_deleted: bool = False

    def assign(self, user: User):
        self.assignee_id = user.id_
