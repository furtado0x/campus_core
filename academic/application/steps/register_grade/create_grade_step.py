from __future__ import annotations
from typing import TYPE_CHECKING

from academic.application.steps.base import BaseStep
from academic.domain.value_objects.grade_value import GradeValue
from academic.models import Grade

if TYPE_CHECKING:
    from academic.application.use_cases.register_grade_use_case import RegisterGradeUseCase


class CreateGradeStep(BaseStep['RegisterGradeUseCase']):
    def _run(self) -> None:
        if self.use_case.input_dto.numeric_value is not None:
            grade_value = GradeValue(numeric=self.use_case.input_dto.numeric_value)
        else:
            grade_value = GradeValue.from_letter(self.use_case.input_dto.letter_value)

        self.use_case.grade = Grade.objects.create(
            enrollment=self.use_case.enrollment,
            value=grade_value.numeric
        )
