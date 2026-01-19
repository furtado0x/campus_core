from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class CreateCourseInput:
    name: str


@dataclass(frozen=True)
class GetCourseStudentsInput:
    course_id: UUID


@dataclass(frozen=True)
class CourseOutput:
    id: UUID
    name: str
