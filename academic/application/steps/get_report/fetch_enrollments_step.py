from __future__ import annotations
from typing import TYPE_CHECKING

from academic.application.steps.base import BaseStep

if TYPE_CHECKING:
    from academic.application.use_cases.get_student_report_use_case import GetStudentReportUseCase


class FetchEnrollmentsStep(BaseStep['GetStudentReportUseCase']):
    def _run(self) -> None:
        self.use_case.enrollments = list(
            self.use_case.student.enrollments.select_related('course').prefetch_related('grades')
        )
