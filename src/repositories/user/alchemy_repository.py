__all__ = ("UserAlchemyRepository",)

from database.models import UserModel
from src.adapters.mappers import UserMapper
from src.database.models import UserModel as AlchemyUser
from ..alchemy import AlchemyRepository


class UserAlchemyRepository(AlchemyRepository):
    model_class = AlchemyUser
    mapper = UserMapper

    def get_by_email(self, email: str) -> UserModel:
        self.session.