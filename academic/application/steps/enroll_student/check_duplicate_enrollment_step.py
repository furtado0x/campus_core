from __future__ import annotations
from typing import TYPE_CHECKING

from academic.application.steps.base import BaseStep
from academic.domain.exceptions import DuplicateEnrollmentException
from academic.models import Enrollment

if TYPE_CHECKING:
    from academic.application.use_cases.enroll_student_use_case import EnrollStudentUseCase


class CheckDuplicateEnrollmentStep(BaseStep['EnrollStudentUseCase']):
    def _run(self) -> None:
        exists = Enrollment.objects.filter(
            student_id=self.use_case.input_dto.student_id,
            course_id=self.use_case.input_dto.course_id
        ).exists()
        if exists:
            raise DuplicateEnrollmentException(
                f'Aluno {self.use_case.input_dto.student_id} já matriculado no curso {self.use_case.input_dto.course_id}'
            )
