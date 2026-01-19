from dataclasses import dataclass
from uuid import UUID

from academic.domain.exceptions import InvalidGradeInputException


@dataclass(frozen=True)
class RegisterGradeInput:
    student_id: UUID
    course_id: UUID
    numeric_value: int | None = None
    letter_value: str | None = None

    def __post_init__(self):
        has_numeric = self.numeric_value is not None
        has_letter = self.letter_value is not None
        if has_numeric == has_letter:
            raise InvalidGradeInputException('Informe numeric_value OU letter_value, não ambos')


@dataclass(frozen=True)
class GetStudentGradesInput:
    student_id: UUID
    course_id: UUID


@dataclass(frozen=True)
class GetStudentAverageInput:
    student_id: UUID
    course_id: UUID


@dataclass(frozen=True)
class GradeOutput:
    id: UUID
    enrollment_id: UUID
    value: int
