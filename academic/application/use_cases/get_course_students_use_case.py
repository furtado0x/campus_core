from dataclasses import dataclass, field

from academic.application.dtos import GetCourseStudentsInput, StudentOutput
from academic.domain.exceptions import CourseNotFoundException
from academic.models import Course


@dataclass
class GetCourseStudentsUseCase:
    input_dto: GetCourseStudentsInput
    output_dto: list[StudentOutput] | None = field(init=False, default=None)

    def run(self) -> None:
        try:
            course = Course.objects.get(id=self.input_dto.course_id)
        except Course.DoesNotExist:
            raise CourseNotFoundException(f'Curso {self.input_dto.course_id} não encontrado')

        self.output_dto = [
            StudentOutput(id=enrollment.student.id, name=enrollment.student.name)
            for enrollment in course.enrollments.select_related('student')
        ]
