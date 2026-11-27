from sqlalchemy.orm import sessionmaker
from src.config.database import DB_URL
from .models import Base
from .engine import get_engine
from contextlib import contextmanager


#
# def make_get_engine():
#     engine = None
#
#     def inner():
#         nonlocal engine
#         if engine:
#             return engine
#         engine = create_engine(DB_URL, poolclass=NullPool)
#         return engine
#     return inner
#
# get_engine = make_get_engine()

session_factory = sessionmaker(bind=get_engine())


def get_session():
    session = session_factory()
    try:
        yield session
    finally:
        session.close()


@contextmanager
def init_and_clear_db():
    engine = get_engine()
    Base.metadata.create_all(engine)
    try:
        yield
    finally:
        engine.dispose()
        Base.metadata.drop_all(engine)
