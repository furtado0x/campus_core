import pytest

from academic.application.dtos import (
    CreateStudentInput,
    CreateCourseInput,
    EnrollStudentInput,
    RegisterGradeInput,
)
from academic.application.use_cases import (
    CreateStudentUseCase,
    CreateCourseUseCase,
    EnrollStudentUseCase,
    RegisterGradeUseCase,
)
from academic.domain.exceptions import (
    StudentNotEnrolledException,
    InvalidGradeInputException,
    GradeOutOfRangeException,
    InvalidLetterGradeException,
)
from academic.models import Grade


@pytest.mark.django_db
class TestRegisterGradeUseCase:
    @pytest.fixture
    def enrolled_student(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Maria'))
        student_uc.run()
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Física'))
        course_uc.run()
        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student_uc.output_dto.id,
                course_id=course_uc.output_dto.id
            )
        ).run()
        return student_uc.output_dto, course_uc.output_dto

    def test_register_grade_with_numeric_value(self, enrolled_student):
        student, course = enrolled_student

        grade_uc = RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student.id,
                course_id=course.id,
                numeric_value=85,
            )
        )
        grade_uc.run()

        assert grade_uc.output_dto.value == 85
        assert Grade.objects.filter(id=grade_uc.output_dto.id).exists()

    def test_register_grade_with_letter_value(self, enrolled_student):
        student, course = enrolled_student

        grade_uc = RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student.id,
                course_id=course.id,
                letter_value='B',
            )
        )
        grade_uc.run()

        assert grade_uc.output_dto.value == 86

    def test_register_multiple_grades(self, enrolled_student):
        student, course = enrolled_student

        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(student_id=student.id, course_id=course.id, numeric_value=80)
        ).run()
        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(student_id=student.id, course_id=course.id, numeric_value=90)
        ).run()

        assert Grade.objects.count() == 2

    def test_student_not_enrolled(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Maria'))
        student_uc.run()
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Física'))
        course_uc.run()

        with pytest.raises(StudentNotEnrolledException):
            RegisterGradeUseCase(
                input_dto=RegisterGradeInput(
                    student_id=student_uc.output_dto.id,
                    course_id=course_uc.output_dto.id,
                    numeric_value=85
                )
            ).run()

    def test_invalid_input_both_values(self, enrolled_student):
        student, course = enrolled_student

        with pytest.raises(InvalidGradeInputException):
            RegisterGradeInput(
                student_id=student.id,
                course_id=course.id,
                numeric_value=85,
                letter_value='B',
            )

    def test_invalid_input_no_values(self, enrolled_student):
        student, course = enrolled_student

        with pytest.raises(InvalidGradeInputException):
            RegisterGradeInput(student_id=student.id, course_id=course.id)

    def test_grade_out_of_range(self, enrolled_student):
        student, course = enrolled_student

        with pytest.raises(GradeOutOfRangeException):
            RegisterGradeUseCase(
                input_dto=RegisterGradeInput(student_id=student.id, course_id=course.id, numeric_value=101)
            ).run()

    def test_invalid_letter_grade(self, enrolled_student):
        student, course = enrolled_student

        with pytest.raises(InvalidLetterGradeException):
            RegisterGradeUseCase(
                input_dto=RegisterGradeInput(student_id=student.id, course_id=course.id, letter_value='E')
            ).run()
