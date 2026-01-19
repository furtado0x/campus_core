import pytest
from uuid import uuid4

from academic.application.dtos import (
    CreateStudentInput,
    CreateCourseInput,
    EnrollStudentInput,
    GetCourseStudentsInput,
)
from academic.application.use_cases import (
    CreateStudentUseCase,
    CreateCourseUseCase,
    EnrollStudentUseCase,
    GetCourseStudentsUseCase,
)
from academic.domain.exceptions import CourseNotFoundException


@pytest.mark.django_db
class TestGetCourseStudentsUseCase:
    def test_returns_students_list(self):
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Fisica'))
        course_uc.run()
        student1_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Maria'))
        student1_uc.run()
        student2_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Joao'))
        student2_uc.run()

        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student1_uc.output_dto.id,
                course_id=course_uc.output_dto.id
            )
        ).run()
        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student2_uc.output_dto.id,
                course_id=course_uc.output_dto.id
            )
        ).run()

        students_uc = GetCourseStudentsUseCase(
            input_dto=GetCourseStudentsInput(course_id=course_uc.output_dto.id)
        )
        students_uc.run()

        assert len(students_uc.output_dto) == 2
        student_names = {s.name for s in students_uc.output_dto}
        assert student_names == {'Maria', 'Joao'}

    def test_returns_empty_list_when_no_enrollments(self):
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Matematica'))
        course_uc.run()

        students_uc = GetCourseStudentsUseCase(
            input_dto=GetCourseStudentsInput(course_id=course_uc.output_dto.id)
        )
        students_uc.run()

        assert students_uc.output_dto == []

    def test_raises_course_not_found(self):
        with pytest.raises(CourseNotFoundException):
            GetCourseStudentsUseCase(
                input_dto=GetCourseStudentsInput(course_id=uuid4())
            ).run()

    def test_returns_single_student(self):
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Historia'))
        course_uc.run()
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Ana'))
        student_uc.run()

        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student_uc.output_dto.id,
                course_id=course_uc.output_dto.id
            )
        ).run()

        students_uc = GetCourseStudentsUseCase(
            input_dto=GetCourseStudentsInput(course_id=course_uc.output_dto.id)
        )
        students_uc.run()

        assert len(students_uc.output_dto) == 1
        assert students_uc.output_dto[0].id == student_uc.output_dto.id
        assert students_uc.output_dto[0].name == 'Ana'

    def test_returns_student_output_with_correct_attributes(self):
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Quimica'))
        course_uc.run()
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Pedro'))
        student_uc.run()

        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student_uc.output_dto.id,
                course_id=course_uc.output_dto.id
            )
        ).run()

        students_uc = GetCourseStudentsUseCase(
            input_dto=GetCourseStudentsInput(course_id=course_uc.output_dto.id)
        )
        students_uc.run()

        student_output = students_uc.output_dto[0]
        assert hasattr(student_output, 'id')
        assert hasattr(student_output, 'name')
        assert student_output.id == student_uc.output_dto.id
        assert student_output.name == 'Pedro'

    def test_multiple_courses_independent(self):
        course1_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Fisica'))
        course1_uc.run()
        course2_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Matematica'))
        course2_uc.run()

        student1_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Maria'))
        student1_uc.run()
        student2_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Joao'))
        student2_uc.run()

        # Maria enrolled in Fisica
        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student1_uc.output_dto.id,
                course_id=course1_uc.output_dto.id
            )
        ).run()

        # Joao enrolled in Matematica
        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student2_uc.output_dto.id,
                course_id=course2_uc.output_dto.id
            )
        ).run()

        # Check Fisica students
        fisica_students_uc = GetCourseStudentsUseCase(
            input_dto=GetCourseStudentsInput(course_id=course1_uc.output_dto.id)
        )
        fisica_students_uc.run()

        assert len(fisica_students_uc.output_dto) == 1
        assert fisica_students_uc.output_dto[0].name == 'Maria'

        # Check Matematica students
        mat_students_uc = GetCourseStudentsUseCase(
            input_dto=GetCourseStudentsInput(course_id=course2_uc.output_dto.id)
        )
        mat_students_uc.run()

        assert len(mat_students_uc.output_dto) == 1
        assert mat_students_uc.output_dto[0].name == 'Joao'
