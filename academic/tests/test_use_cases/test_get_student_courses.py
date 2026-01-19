import pytest
from uuid import uuid4

from academic.application.dtos import (
    CreateStudentInput,
    CreateCourseInput,
    EnrollStudentInput,
    GetStudentCoursesInput,
)
from academic.application.use_cases import (
    CreateStudentUseCase,
    CreateCourseUseCase,
    EnrollStudentUseCase,
    GetStudentCoursesUseCase,
)
from academic.domain.exceptions import StudentNotFoundException


@pytest.mark.django_db
class TestGetStudentCoursesUseCase:
    def test_returns_courses_list(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Maria'))
        student_uc.run()
        course1_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Fisica'))
        course1_uc.run()
        course2_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Matematica'))
        course2_uc.run()

        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student_uc.output_dto.id,
                course_id=course1_uc.output_dto.id
            )
        ).run()
        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student_uc.output_dto.id,
                course_id=course2_uc.output_dto.id
            )
        ).run()

        courses_uc = GetStudentCoursesUseCase(
            input_dto=GetStudentCoursesInput(student_id=student_uc.output_dto.id)
        )
        courses_uc.run()

        assert len(courses_uc.output_dto) == 2
        course_names = {c.name for c in courses_uc.output_dto}
        assert course_names == {'Fisica', 'Matematica'}

    def test_returns_empty_list_when_no_enrollments(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Joao'))
        student_uc.run()

        courses_uc = GetStudentCoursesUseCase(
            input_dto=GetStudentCoursesInput(student_id=student_uc.output_dto.id)
        )
        courses_uc.run()

        assert courses_uc.output_dto == []

    def test_raises_student_not_found(self):
        with pytest.raises(StudentNotFoundException):
            GetStudentCoursesUseCase(
                input_dto=GetStudentCoursesInput(student_id=uuid4())
            ).run()

    def test_returns_single_course(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Ana'))
        student_uc.run()
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Historia'))
        course_uc.run()

        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student_uc.output_dto.id,
                course_id=course_uc.output_dto.id
            )
        ).run()

        courses_uc = GetStudentCoursesUseCase(
            input_dto=GetStudentCoursesInput(student_id=student_uc.output_dto.id)
        )
        courses_uc.run()

        assert len(courses_uc.output_dto) == 1
        assert courses_uc.output_dto[0].id == course_uc.output_dto.id
        assert courses_uc.output_dto[0].name == 'Historia'

    def test_returns_course_output_with_correct_attributes(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Pedro'))
        student_uc.run()
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Quimica'))
        course_uc.run()

        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student_uc.output_dto.id,
                course_id=course_uc.output_dto.id
            )
        ).run()

        courses_uc = GetStudentCoursesUseCase(
            input_dto=GetStudentCoursesInput(student_id=student_uc.output_dto.id)
        )
        courses_uc.run()

        course_output = courses_uc.output_dto[0]
        assert hasattr(course_output, 'id')
        assert hasattr(course_output, 'name')
        assert course_output.id == course_uc.output_dto.id
        assert course_output.name == 'Quimica'
