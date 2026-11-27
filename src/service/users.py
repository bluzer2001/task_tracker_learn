from src.exceptions.base import EntityNotFound
from src.models import User
from src.repositories import UserAlchemyRepository


class UserService:
    def __init__(self, repository: UserAlchemyRepository):
        self.repository = repository

    def create(self, **kwargs) -> User:
        user = User(**kwargs)
        self.repository.add(user, commit=True)
        return user

    def update(self, user_id: str, **kwargs) -> User:
        user = self.repository.get_by_id(user_id)
        user.update(**kwargs)
        return self.repository.update(user, commit=True)

    def get_users(self, is_blocked: bool | None = None) -> list[User]:
        if is_blocked is None:
            return self.repository.get_all()
        return self.repository.filter(is_blocked=is_blocked)

    def get(self, user_id: str) -> User:
        user = self.repository.get_by_id(user_id)
        if not user:
            raise EntityNotFound(User, user_id)
        return user

    def delete(self, user_id: str) -> bool:
        return self.repository.delete(user_id)
