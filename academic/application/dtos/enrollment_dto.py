from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class EnrollStudentInput:
    student_id: UUID
    course_id: UUID


@dataclass(frozen=True)
class EnrollmentOutput:
    id: UUID
    student_id: UUID
    course_id: UUID
