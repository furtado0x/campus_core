import pytest
from uuid import uuid4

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
    GetStudentReportUseCase,
    GetStudentReportInput,
)
from academic.domain.exceptions import StudentNotFoundException


@pytest.mark.django_db
class TestGetStudentReportUseCase:
    def test_get_report_single_course(self):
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
        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student_uc.output_dto.id,
                course_id=course_uc.output_dto.id,
                numeric_value=85
            )
        ).run()

        report_uc = GetStudentReportUseCase(
            input_dto=GetStudentReportInput(student_id=student_uc.output_dto.id)
        )
        report_uc.run()

        assert report_uc.output_dto.student_id == student_uc.output_dto.id
        assert report_uc.output_dto.student_name == 'Maria'
        assert len(report_uc.output_dto.courses) == 1
        assert report_uc.output_dto.courses[0].course_name == 'Física'
        assert report_uc.output_dto.courses[0].grades == [85]
        assert report_uc.output_dto.courses[0].average == 85
        assert report_uc.output_dto.courses[0].average_as_letter == 'B'

    def test_get_report_multiple_grades(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='João'))
        student_uc.run()
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Matemática'))
        course_uc.run()
        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student_uc.output_dto.id,
                course_id=course_uc.output_dto.id
            )
        ).run()
        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student_uc.output_dto.id,
                course_id=course_uc.output_dto.id,
                numeric_value=80
            )
        ).run()
        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student_uc.output_dto.id,
                course_id=course_uc.output_dto.id,
                numeric_value=90
            )
        ).run()

        report_uc = GetStudentReportUseCase(
            input_dto=GetStudentReportInput(student_id=student_uc.output_dto.id)
        )
        report_uc.run()

        assert report_uc.output_dto.courses[0].grades == [80, 90]
        assert report_uc.output_dto.courses[0].average == 85
        assert report_uc.output_dto.courses[0].average_as_letter == 'B'

    def test_get_report_multiple_courses(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Ana'))
        student_uc.run()
        math_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Matemática'))
        math_uc.run()
        physics_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Física'))
        physics_uc.run()

        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student_uc.output_dto.id,
                course_id=math_uc.output_dto.id
            )
        ).run()
        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student_uc.output_dto.id,
                course_id=physics_uc.output_dto.id
            )
        ).run()

        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student_uc.output_dto.id,
                course_id=math_uc.output_dto.id,
                numeric_value=95
            )
        ).run()
        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student_uc.output_dto.id,
                course_id=physics_uc.output_dto.id,
                numeric_value=75
            )
        ).run()

        report_uc = GetStudentReportUseCase(
            input_dto=GetStudentReportInput(student_id=student_uc.output_dto.id)
        )
        report_uc.run()

        assert len(report_uc.output_dto.courses) == 2

    def test_get_report_no_grades(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Pedro'))
        student_uc.run()
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='História'))
        course_uc.run()
        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student_uc.output_dto.id,
                course_id=course_uc.output_dto.id
            )
        ).run()

        report_uc = GetStudentReportUseCase(
            input_dto=GetStudentReportInput(student_id=student_uc.output_dto.id)
        )
        report_uc.run()

        assert report_uc.output_dto.courses[0].grades == []
        assert report_uc.output_dto.courses[0].average == 0
        assert report_uc.output_dto.courses[0].average_as_letter == 'F'

    def test_student_not_found(self):
        with pytest.raises(StudentNotFoundException):
            report_uc = GetStudentReportUseCase(
                input_dto=GetStudentReportInput(student_id=uuid4())
            )
            report_uc.run()

    def test_grades_as_letters(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='Lucas'))
        student_uc.run()
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Química'))
        course_uc.run()
        EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student_uc.output_dto.id,
                course_id=course_uc.output_dto.id
            )
        ).run()
        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student_uc.output_dto.id,
                course_id=course_uc.output_dto.id,
                numeric_value=98
            )
        ).run()
        RegisterGradeUseCase(
            input_dto=RegisterGradeInput(
                student_id=student_uc.output_dto.id,
                course_id=course_uc.output_dto.id,
                numeric_value=55
            )
        ).run()

        report_uc = GetStudentReportUseCase(
            input_dto=GetStudentReportInput(student_id=student_uc.output_dto.id)
        )
        report_uc.run()

        assert report_uc.output_dto.courses[0].grades_as_letters == ['A+', 'F']
