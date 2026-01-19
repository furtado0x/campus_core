from __future__ import annotations
from typing import TYPE_CHECKING

from academic.application.steps.base import BaseStep
from academic.domain.exceptions import StudentNotFoundException
from academic.models import Student

if TYPE_CHECKING:
    from academic.application.use_cases.get_student_report_use_case import GetStudentReportUseCase


class ValidateStudentExistsStep(BaseStep['GetStudentReportUseCase']):
    def _run(self) -> None:
        try:
            self.use_case.student = Student.objects.get(id=self.use_case.input_dto.student_id)
        except Student.DoesNotExist:
            raise StudentNotFoundException(f'Aluno {self.use_case.input_dto.student_id} não encontrado')
