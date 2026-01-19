from dataclasses import dataclass, field

from academic.application.dtos import CreateStudentInput, StudentOutput
from academic.models import Student


@dataclass
class CreateStudentUseCase:
    input_dto: CreateStudentInput
    output_dto: StudentOutput | None = field(init=False, default=None)

    def run(self) -> None:
        student = Student.objects.create(name=self.input_dto.name)
        self.output_dto = StudentOutput(id=student.id, name=student.name)
