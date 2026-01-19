from dataclasses import dataclass, field

from academic.application.dtos import GetStudentCoursesInput, CourseOutput
from academic.domain.exceptions import StudentNotFoundException
from academic.models import Student


@dataclass
class GetStudentCoursesUseCase:
    input_dto: GetStudentCoursesInput
    output_dto: list[CourseOutput] | None = field(init=False, default=None)

    def run(self) -> None:
        try:
            student = Student.objects.get(id=self.input_dto.student_id)
        except Student.DoesNotExist:
            raise StudentNotFoundException(f'Aluno {self.input_dto.student_id} não encontrado')

        self.output_dto = [
            CourseOutput(id=enrollment.course.id, name=enrollment.course.name)
            for enrollment in student.enrollments.select_related('course')
        ]
