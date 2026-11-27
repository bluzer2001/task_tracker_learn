from fastapi import Depends
from sqlalchemy.orm import Session

from src.database.sqllite import get_session
from src.repositories.user import UserAlchemyRepository


def get_user_repository(session: Session = Depends(get_session)):
    return UserAlchemyRepository(session)
