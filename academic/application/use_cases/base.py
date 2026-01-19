from abc import ABC
from typing import TYPE_CHECKING

from django.db import transaction

if TYPE_CHECKING:
    from academic.application.steps.base import BaseStep


class BaseUseCase(ABC):
    _steps: list[type["BaseStep"]]

    def __init__(self, steps: list[type["BaseStep"]] | None = None) -> None:
        self._steps = steps or []

    def run(self) -> None:
        with transaction.atomic():
            for step_class in self._steps:
                step = step_class(use_case=self)
                step.execute()
