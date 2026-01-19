from dataclasses import dataclass, field

from django.db.models import Avg

from academic.application.dtos import GetStudentAverageInput
from academic.domain.exceptions import StudentNotEnrolledException
from academic.models import Enrollment


@dataclass
class GetStudentAverageUseCase:
    input_dto: GetStudentAverageInput
    output_dto: int | None = field(init=False, default=None)

    def run(self) -> None:
        try:
            enrollment = Enrollment.objects.get(
                student_id=self.input_dto.student_id,
                course_id=self.input_dto.course_id
            )
        except Enrollment.DoesNotExist:
            raise StudentNotEnrolledException(
                f'Aluno {self.input_dto.student_id} não matriculado no curso {self.input_dto.course_id}'
            )

        result = enrollment.grades.aggregate(average=Avg('value'))
        self.output_dto = round(result['average']) if result['average'] is not None else 0
