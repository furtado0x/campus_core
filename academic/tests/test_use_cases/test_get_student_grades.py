import pytest
from uuid import uuid4

from academic.application.dtos import (
    CreateStudentInput,
    CreateCourseInput,
    EnrollStudentInput,
    RegisterGradeInput,
    GetStudentGradesInput,
)
from academic.application.use_cases import (
    CreateStudentUseCase,
    CreateCourseUseCase,
    EnrollStudentUseCase,
    RegisterGradeUseCase,
    GetStudentGradesUseCase,
)
from academic.domain.exceptions import StudentNotEnrolledException


@pytest.mark.django_db
class TestGetStudentGradesUseCase:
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

    def test_returns_grades_list(self, enrolled_student):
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
                numeric_value=90
            )
        ).run()

        grades_uc = GetStudentGradesUseCase(
            input_dto=GetStudentGradesInput(
                student_id=student.id,
                course_id=course.id
            )
        )
        grades_uc.run()

        assert grades_uc.output_dto == [85, 90]

    def test_returns_empty_list_when_no_grades(self, enrolled_student):
        student, course = enrolled_student

        grades_uc = GetStudentGradesUseCase(
            input_dto=GetStudentGradesInput(
                student_id=student.id,
                course_id=course.id
            )
        )
        grades_uc.run()

        assert grades_uc.output_dto == []

    def test_raises_when_not_enrolled(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Joao'))
        student_uc.run()
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Matematica'))
        course_uc.run()

        with pytest.raises(StudentNotEnrolledException):
            GetStudentGradesUseCase(
                input_dto=GetStudentGradesInput(
                    student_id=student_uc.output_dto.id,
                    course_id=course_uc.output_dto.id
                )
            ).run()

    def test_raises_with_invalid_student_id(self):
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Historia'))
        course_uc.run()

        with pytest.raises(StudentNotEnrolledException):
            GetStudentGradesUseCase(
                input_dto=GetStudentGradesInput(
                    student_id=uuid4(),
                    course_id=course_uc.output_dto.id
                )
            ).run()

    def test_raises_with_invalid_course_id(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Ana'))
        student_uc.run()

        with pytest.raises(StudentNotEnrolledException):
            GetStudentGradesUseCase(
                input_dto=GetStudentGradesInput(
                    student_id=student_uc.output_dto.id,
                    course_id=uuid4()
                )
            ).run()

    def test_returns_grades_in_order(self, enrolled_student):
        student, course = enrolled_student

        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student.id,
                course_id=course.id,
                numeric_value=70
            )
        ).run()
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

        grades_uc = GetStudentGradesUseCase(
            input_dto=GetStudentGradesInput(
                student_id=student.id,
                course_id=course.id
            )
        )
        grades_uc.run()

        assert grades_uc.output_dto == [70, 80, 90]
