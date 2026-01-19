from __future__ import annotations
from typing import TYPE_CHECKING

from academic.application.steps.base import BaseStep
from academic.domain.exceptions import StudentNotEnrolledException
from academic.models import Enrollment

if TYPE_CHECKING:
    from academic.application.use_cases.register_grade_use_case import RegisterGradeUseCase


class ValidateEnrollmentStep(BaseStep['RegisterGradeUseCase']):
    def _run(self) -> None:
        try:
            self.use_case.enrollment = Enrollment.objects.get(
                student_id=self.use_case.input_dto.student_id,
                course_id=self.use_case.input_dto.course_id
            )
        except Enrollment.DoesNotExist:
            raise StudentNotEnrolledException(
                f'Aluno {self.use_case.input_dto.student_id} não matriculado no curso {self.use_case.input_dto.course_id}'
            )
