

class EntityNotFound(Exception):

    def __init__(self, model_name: str, model_id: str):
        self.model_name = model_name
        self.message = f"Нет объекта {model_name} с id = {model_id}"

        super().__init__(self.message)

    def __str__(self):
        return self.message