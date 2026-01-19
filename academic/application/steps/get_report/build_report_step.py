from __future__ import annotations
from typing import TYPE_CHECKING

from academic.application.dtos import CourseReportDTO, StudentReportDTO
from academic.application.steps.base import BaseStep
from academic.domain.value_objects.grade_value import GradeValue

if TYPE_CHECKING:
    from academic.application.use_cases.get_student_report_use_case import GetStudentReportUseCase
    from academic.domain.models import Enrollment


class BuildReportStep(BaseStep['GetStudentReportUseCase']):
    def _run(self) -> None:
        self.use_case.output_dto = StudentReportDTO(
            student_id=self.use_case.student.id,
            student_name=self.use_case.student.name,
            courses=[self._build_course_report(e) for e in self.use_case.enrollments],
        )

    def _build_course_report(self, enrollment: 'Enrollment') -> CourseReportDTO:
        grades = [g.value for g in enrollment.grades.all()]
        average = round(sum(grades) / len(grades)) if grades else 0
        return CourseReportDTO(
            course_id=enrollment.course.id,
            course_name=enrollment.course.name,
            grades=grades,
            grades_as_letters=[GradeValue(numeric=g).to_letter() for g in grades],
            average=average,
            average_as_letter=GradeValue(numeric=average).to_letter() if grades else 'F',
        )
