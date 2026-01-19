import pytest
from uuid import uuid4

from academic.application.dtos import (
    CreateStudentInput,
    CreateCourseInput,
    EnrollStudentInput,
    RegisterGradeInput,
    GetStudentAverageInput,
)
from academic.application.use_cases import (
    CreateStudentUseCase,
    CreateCourseUseCase,
    EnrollStudentUseCase,
    RegisterGradeUseCase,
    GetStudentAverageUseCase,
)
from academic.domain.exceptions import StudentNotEnrolledException


@pytest.mark.django_db
class TestGetStudentAverageUseCase:
    @pytest.fixture
    def enrolled_student(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Maria'))
        student_uc.run()
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Fisica'))
        course_uc.run()
        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student_uc.output_dto.id,
                course_id=course_uc.output_dto.id
            )
        ).run()
        return student_uc.output_dto, course_uc.output_dto

    def test_calculates_average_correctly(self, enrolled_student):
        student, course = enrolled_student

        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student.id,
                course_id=course.id,
                numeric_value=80
            )
        ).run()
        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student.id,
                course_id=course.id,
                numeric_value=90
            )
        ).run()

        average_uc = GetStudentAverageUseCase(
            input_dto=GetStudentAverageInput(
                student_id=student.id,
                course_id=course.id
            )
        )
        average_uc.run()

        assert average_uc.output_dto == 85

    def test_returns_zero_when_no_grades(self, enrolled_student):
        student, course = enrolled_student

        average_uc = GetStudentAverageUseCase(
            input_dto=GetStudentAverageInput(
                student_id=student.id,
                course_id=course.id
            )
        )
        average_uc.run()

        assert average_uc.output_dto == 0

    def test_rounds_to_nearest_integer_up(self, enrolled_student):
        student, course = enrolled_student

        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student.id,
                course_id=course.id,
                numeric_value=85
            )
        ).run()
        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student.id,
                course_id=course.id,
                numeric_value=86
            )
        ).run()

        average_uc = GetStudentAverageUseCase(
            input_dto=GetStudentAverageInput(
                student_id=student.id,
                course_id=course.id
            )
        )
        average_uc.run()

        # (85 + 86) / 2 = 85.5 -> rounds to 86
        assert average_uc.output_dto == 86

    def test_rounds_to_nearest_integer_down(self, enrolled_student):
        student, course = enrolled_student

        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student.id,
                course_id=course.id,
                numeric_value=80
            )
        ).run()
        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student.id,
                course_id=course.id,
                numeric_value=81
            )
        ).run()

        average_uc = GetStudentAverageUseCase(
            input_dto=GetStudentAverageInput(
                student_id=student.id,
                course_id=course.id
            )
        )
        average_uc.run()

        # (80 + 81) / 2 = 80.5 -> rounds to 80 (banker's rounding)
        assert average_uc.output_dto == 80

    def test_single_grade_returns_same_value(self, enrolled_student):
        student, course = enrolled_student

        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student.id,
                course_id=course.id,
                numeric_value=75
            )
        ).run()

        average_uc = GetStudentAverageUseCase(
            input_dto=GetStudentAverageInput(
                student_id=student.id,
                course_id=course.id
            )
        )
        average_uc.run()

        assert average_uc.output_dto == 75

    def test_raises_when_not_enrolled(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Joao'))
        student_uc.run()
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Matematica'))
        course_uc.run()

        with pytest.raises(StudentNotEnrolledException):
            GetStudentAverageUseCase(
                input_dto=GetStudentAverageInput(
                    student_id=student_uc.output_dto.id,
                    course_id=course_uc.output_dto.id
                )
            ).run()

    def test_raises_with_invalid_student_id(self):
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Historia'))
        course_uc.run()

        with pytest.raises(StudentNotEnrolledException):
            GetStudentAverageUseCase(
                input_dto=GetStudentAverageInput(
                    student_id=uuid4(),
                    course_id=course_uc.output_dto.id
                )
            ).run()

    def test_raises_with_invalid_course_id(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Ana'))
        student_uc.run()

        with pytest.raises(StudentNotEnrolledException):
            GetStudentAverageUseCase(
                input_dto=GetStudentAverageInput(
                    student_id=student_uc.output_dto.id,
                    course_id=uuid4()
                )
            ).run()

    def test_average_with_multiple_grades(self, enrolled_student):
        student, course = enrolled_student

        grades = [70, 80, 90, 100]
        for grade in grades:
            RegisterGradeUseCase(
                input_dto=RegisterGradeInput(
                    student_id=student.id,
                    course_id=course.id,
                    numeric_value=grade
                )
            ).run()

        average_uc = GetStudentAverageUseCase(
            input_dto=GetStudentAverageInput(
                student_id=student.id,
                course_id=course.id
            )
        )
        average_uc.run()

        # (70 + 80 + 90 + 100) / 4 = 85
        assert average_uc.output_dto == 85
