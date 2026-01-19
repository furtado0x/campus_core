from dataclasses import dataclass, field

from academic.application.dtos import GetStudentGradesInput
from academic.domain.exceptions import StudentNotEnrolledException
from academic.models import Enrollment


@dataclass
class GetStudentGradesUseCase:
    input_dto: GetStudentGradesInput
    output_dto: list[int] | None = field(init=False, default=None)

    def run(self) -> None:
        try:
            enrollment = Enrollment.objects.prefetch_related('grades').get(
                student_id=self.input_dto.student_id,
                course_id=self.input_dto.course_id
            )
        except Enrollment.DoesNotExist:
            raise StudentNotEnrolledException(
                f'Aluno {self.input_dto.student_id} não matriculado no curso {self.input_dto.course_id}'
            )

        self.output_dto = [g.value for g in enrollment.grades.all()]
