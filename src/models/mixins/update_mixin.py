from dataclasses import fields


class UpdateMixin:
    def update(self, **kwargs):
        editable = {f.name for f in fields(self)} - {"id_"}
        unknown = set(kwargs) - editable
        if unknown:
            raise TypeError(f"Нельзя изменить поля: {', '.join(sorted(unknown))}")

        for name, value in kwargs.items():
            if value is not None:
                setattr(self, name, value)
        return self
