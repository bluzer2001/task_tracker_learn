from fastapi import Depends
from src.api.dependencies import get_user_repository

from src.service.users import UserService
from src.repositories.user import UserAlchemyRepository


def get_user_service(user_repo: UserAlchemyRepository = Depends(get_user_repository)):
    return UserService(user_repo)
