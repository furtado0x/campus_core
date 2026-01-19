from __future__ import annotations
from typing import TYPE_CHECKING

from academic.application.steps.base import BaseStep
from academic.domain.exceptions import CourseNotFoundException
from academic.models import Course

if TYPE_CHECKING:
    from academic.application.use_cases.enroll_student_use_case import EnrollStudentUseCase


class ValidateCourseExistsStep(BaseStep['EnrollStudentUseCase']):
    def _run(self) -> None:
        try:
            self.use_case.course = Course.objects.get(id=self.use_case.input_dto.course_id)
        except Course.DoesNotExist:
            raise CourseNotFoundException(f'Curso {self.use_case.input_dto.course_id} não encontrado')
