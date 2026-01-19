from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class GetStudentReportInput:
    student_id: UUID


@dataclass(frozen=True)
class CourseReportDTO:
    course_id: UUID
    course_name: str
    grades: list[int]
    grades_as_letters: list[str]
    average: int
    average_as_letter: str


@dataclass(frozen=True)
class StudentReportDTO:
    student_id: UUID
    student_name: str
    courses: list[CourseReportDTO]
