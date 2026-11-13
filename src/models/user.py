__all__ = ("User", )

from dataclasses import dataclass, field, fields
from .mixins import UpdateMixin
import uuid

@dataclass
class User(UpdateMixin):
    email: str
    name: str
    id_: uuid.UUID = field(default_factory=uuid.uuid4)
    is_blocked: bool = False
