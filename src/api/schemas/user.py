import uuid

from pydantic import BaseModel, Field


class UserDetailsSchema(BaseModel):
    id_: uuid.UUID = Field(serialization_alias="id")
    name: str
    is_blocked: bool
    email: str


class UserCreateSchema(BaseModel):
    name: str
    email: str
    is_blocked: bool = False


class UserUpdateSchema(BaseModel):
    name: str | None = None
    email: str | None = None
    is_blocked: bool | None = None
