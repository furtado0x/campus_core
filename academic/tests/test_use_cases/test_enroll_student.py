import pytest
from uuid import uuid4

from academic.application.dtos import CreateStudentInput, CreateCourseInput, EnrollStudentInput
from academic.application.use_cases import CreateStudentUseCase, CreateCourseUseCase, EnrollStudentUseCase
from academic.domain.exceptions import (
    StudentNotFoundException,
    CourseNotFoundException,
    DuplicateEnrollmentException,
)
from academic.models import Enrollment


@pytest.mark.django_db
class TestEnrollStudentUseCase:
    def test_enroll_student_successfully(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='João'))
        student_uc.run()
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Matemática'))
        course_uc.run()

        enroll_uc = EnrollStudentUseCase(
            input_dto=EnrollStudentInput(
                student_id=student_uc.output_dto.id,
                course_id=course_uc.output_dto.id
            )
        )
        enroll_uc.run()

        assert enroll_uc.output_dto.student_id == student_uc.output_dto.id
        assert enroll_uc.output_dto.course_id == course_uc.output_dto.id
        assert Enrollment.objects.filter(id=enroll_uc.output_dto.id).exists()

    def test_cannot_enroll_twice(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='João'))
        student_uc.run()
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Matemática'))
        course_uc.run()
        input_dto = EnrollStudentInput(
            student_id=student_uc.output_dto.id,
            course_id=course_uc.output_dto.id
        )

        EnrollStudentUseCase(input_dto=input_dto).run()

        with pytest.raises(DuplicateEnrollmentException):
            EnrollStudentUseCase(input_dto=input_dto).run()

    def test_student_not_found(self):
        course_uc = CreateCourseUseCase(input_dto=CreateCourseInput(name='Matemática'))
        course_uc.run()
        input_dto = EnrollStudentInput(student_id=uuid4(), course_id=course_uc.output_dto.id)

        with pytest.raises(StudentNotFoundException):
            EnrollStudentUseCase(input_dto=input_dto).run()

    def test_course_not_found(self):
        student_uc = CreateStudentUseCase(input_dto=CreateStudentInput(name='João'))
        student_uc.run()
        input_dto = EnrollStudentInput(student_id=student_uc.output_dto.id, course_id=uuid4())

        with pytest.raises(CourseNotFoundException):
            EnrollStudentUseCase(input_dto=input_dto).run()
