"""
Довольно неудобно использовать встроенный валидатор NumberRange для ограничения числа по его длине.
Создадим свой для поля phone. Создайте валидатор обоими способами.
Валидатор должен принимать на вход параметры min и max — минимальная и максимальная длина,
а также опциональный параметр message (см. рекомендации к предыдущему заданию).
"""
from typing import Optional

from flask_wtf import FlaskForm
from wtforms import Field
from wtforms.validators import ValidationError


def number_length(min: int, max: int, message: Optional[str] = None):
    def _number_length(form: FlaskForm, field: Field):
        value = field.data
        if value is None:
            return

        length = len(str(value))
        if length < min or length > max:
            raise ValidationError(message or f"Number length must be between {min} and {max}")

    return _number_length


class NumberLength:
    def __init__(self, min: int, max: int, message: Optional[str] = None):
        self.min = min
        self.max = max
        self.message = message

    def __call__(self, form: FlaskForm, field: Field):
        value = field.data
        if value is None:
            return

        length = len(str(value))
        if length < self.min or length > self.max:
            raise ValidationError(
                self.message or f"Number length must be between {self.min} and {self.max}"
            )
