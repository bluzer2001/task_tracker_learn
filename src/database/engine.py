from sqlalchemy import create_engine, NullPool
from src.config.database import DB_URL


def make_get_engine():
    engine = None

    def inner():
        nonlocal engine
        if engine:
            return engine
        engine = create_engine(DB_URL, poolclass=NullPool)
        return engine

    return inner


get_engine = make_get_engine()
