from abc import abstractmethod

from pydantic._internal import _generate_schema
from sqlalchemy import select, and_, Result
from sqlalchemy.orm import Session
from typing import Type, Iterable

from src.exceptions import EntityNotFound
from src.adapters.base import Mapper
from src.database.models import Base
from src.repositories.base import BaseRepository
from src.protocols import EntityType, Entity


class AlchemyRepository(BaseRepository):
    def __init__(self, session: Session):
        self.session = session

    @property
    @abstractmethod
    def model_class(self) -> Type[Base]:
        pass

    @property
    @abstractmethod
    def mapper(self) -> Mapper:
        pass

    def add(self, entity: Entity, commit: bool = False):
        model = self.mapper.to_model(entity)
        self.session.add(model)
        if commit:
            self.session.commit()

    def get_all(self) -> list:
        return self.filter()

    def get_by_id(self, id_: str) -> Entity | None:
        model = self.session.get(self.model_class, id_)

        if not model or model.is_deleted:
            raise EntityNotFound(self.model_class.__name__, id_)

        return self.mapper.to_entity(model)

    def update(self, entity: Entity, commit: bool = False):
        model = self.session.get(self.model_class, entity.id_)
        if not model:
            raise EntityNotFound(self.model_class.__name__, entity.id_)
        self.mapper.update_model(entity=entity, model=model)
        if commit:
            self.session.commit()
        return entity

    def filter(self, is_deleted: bool | None = None, **kwargs):
        models = self._filter(is_deleted=is_deleted, **kwargs).scalars().all()
        return self.mapper.many_to_entities(models)

    def get_by(self, is_deleted: bool | None = None, **kwargs):
        model = self._filter(is_deleted=is_deleted, **kwargs).scalar_one()
        return self.mapper.to_entity(model)


    def delete(self, id_: str):
        model = self.session.get(self.model_class, id_)
        if not model or model.is_deleted:
            return False
        model.is_deleted = True
        self.session.commit()
        return True

    def _generate_filters(self, kwargs: dict) -> list:
        filters = []
        for column_name, value in kwargs.items():
            column = getattr(self.model_class, column_name)
            filters.append(column == value)
        return filters

    def _add_has_deleted_to_kwargs(
        self, is_deleted: bool | None, filters: dict
    ):
        if is_deleted is not None:
            filters["is_deleted"] = is_deleted
        else:
            filters["is_deleted"] = False

    def _filter(
        self, is_deleted: bool | None = None, **kwargs
    ) -> Result[tuple[Base]]:
        stmt = select(self.model_class)

        self._add_has_deleted_to_kwargs(is_deleted, kwargs)
        filters = self._generate_filters(kwargs)
        if filters:
            stmt = stmt.where(and_(*filters))

        return self.session.execute(stmt)
