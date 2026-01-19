from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Generic, TypeVar

if TYPE_CHECKING:
    from academic.application.use_cases.base import BaseUseCase

T = TypeVar('T', bound='BaseUseCase')


class BaseStep(ABC, Generic[T]):
    def __init__(self, use_case: T) -> None:
        self.use_case = use_case

    def execute(self) -> None:
        self._run()

    @abstractmethod
    def _run(self) -> None:
        ...
