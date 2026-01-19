from __future__ import annotations
from typing import TYPE_CHECKING

from academic.application.steps.base import BaseStep
from academic.models import Enrollment

if TYPE_CHECKING:
    from academic.application.use_cases.enroll_student_use_case import EnrollStudentUseCase


class CreateEnrollmentStep(BaseStep['EnrollStudentUseCase']):
    def _run(self) -> None:
        self.use_case.enrollment = Enrollment.objects.create(
            student=self.use_case.student,
            course=self.use_case.course
        )
