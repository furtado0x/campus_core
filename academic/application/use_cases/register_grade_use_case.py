from dataclasses import dataclass, field

from academic.application.dtos import RegisterGradeInput, GradeOutput
from academic.application.use_cases.base import BaseUseCase
from academic.application.steps.register_grade import ValidateEnrollmentStep, CreateGradeStep
from academic.models import Enrollment, Grade


@dataclass
class RegisterGradeUseCase(BaseUseCase):
    input_dto: RegisterGradeInput

    enrollment: Enrollment | None = field(init=False, default=None)
    grade: Grade | None = field(init=False, default=None)

    output_dto: GradeOutput | None = field(init=False, default=None)

    def __post_init__(self) -> None:
        super().__init__(
            steps=[
                ValidateEnrollmentStep,
                CreateGradeStep,
            ]
        )

    def run(self) -> None:
        super().run()
        self.output_dto = GradeOutput(
            id=self.grade.id,
            enrollment_id=self.grade.enrollment_id,
            value=self.grade.value,
        )
