__all__ = ("UserModel",)

import uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import UUID

from src.database.models import TaskModel
from .base import Base


class UserModel(Base):
    __tablename__ = "user"
    name: Mapped[str]
    email: Mapped[str]
    password_hash: Mapped[str]
    is_blocked: Mapped[bool] = mapped_column(default=False)

    tasks: Mapped[list["TaskModel"]] = relationship(
        "TaskModel", back_populates="assignee"
    )
