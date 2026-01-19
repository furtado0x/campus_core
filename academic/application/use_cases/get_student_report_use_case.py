from dataclasses import dataclass, field

from academic.application.dtos import GetStudentReportInput, StudentReportDTO
from academic.application.use_cases.base import BaseUseCase
from academic.application.steps.get_report import ValidateStudentExistsStep, FetchEnrollmentsStep, BuildReportStep
from academic.models import Student, Enrollment


@dataclass
class GetStudentReportUseCase(BaseUseCase):
    input_dto: GetStudentReportInput

    student: Student | None = field(init=False, default=None)
    enrollments: list[Enrollment] | None = field(init=False, default=None)

    output_dto: StudentReportDTO | None = field(init=False, default=None)

    def __post_init__(self) -> None:
        super().__init__(
            steps=[
                ValidateStudentExistsStep,
                FetchEnrollmentsStep,
                BuildReportStep,
            ]
        )
