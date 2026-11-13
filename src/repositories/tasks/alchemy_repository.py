__all__ = ("TaskAlchemyRepository",)


from src.adapters.mappers import TaskMapper
from src.database.models import TaskModel as AlchemyTask
from ..alchemy import AlchemyRepository



class TaskAlchemyRepository(AlchemyRepository):
    model_class = AlchemyTask
    mapper = TaskMapper
