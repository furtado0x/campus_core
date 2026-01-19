from dataclasses import dataclass, field

from academic.application.dtos import CreateCourseInput, CourseOutput
from academic.models import Course


@dataclass
class CreateCourseUseCase:
    input_dto: CreateCourseInput
    output_dto: CourseOutput | None = field(init=False, default=None)

    def run(self) -> None:
        course = Course.objects.create(name=self.input_dto.name)
        self.output_dto = CourseOutput(id=course.id, name=course.name)
