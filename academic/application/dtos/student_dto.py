from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class CreateStudentInput:
    name: str


@dataclass(frozen=True)
class GetStudentCoursesInput:
    student_id: UUID


@dataclass(frozen=True)
class StudentOutput:
    id: UUID
    name: str
