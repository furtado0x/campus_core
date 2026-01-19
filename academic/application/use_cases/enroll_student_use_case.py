from dataclasses import dataclass, field

from academic.application.dtos import EnrollStudentInput, EnrollmentOutput
from academic.application.use_cases.base import BaseUseCase
from academic.application.steps.enroll_student import (
    ValidateStudentExistsStep,
    ValidateCourseExistsStep,
    CheckDuplicateEnrollmentStep,
    CreateEnrollmentStep,
)
from academic.models import Student, Course, Enrollment


@dataclass
class EnrollStudentUseCase(BaseUseCase):
    input_dto: EnrollStudentInput

    student: Student | None = field(init=False, default=None)
    course: Course | None = field(init=False, default=None)
    enrollment: Enrollment | None = field(init=False, default=None)

    output_dto: EnrollmentOutput | None = field(init=False, default=None)

    def __post_init__(self) -> None:
        super().__init__(
            steps=[
                ValidateStudentExistsStep,
                ValidateCourseExistsStep,
                CheckDuplicateEnrollmentStep,
                CreateEnrollmentStep,
            ]
        )

    def run(self) -> None:
        super().run()
        self.output_dto = EnrollmentOutput(
            id=self.enrollment.id,
            student_id=self.enrollment.student_id,
            course_id=self.enrollment.course_id,
        )
