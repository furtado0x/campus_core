import pytest

from academic.application.dtos import CreateStudentInput
from academic.application.use_cases import CreateStudentUseCase
from academic.models import Student


@pytest.mark.django_db
class TestCreateStudentUseCase:
    def test_create_student(self):
        use_case = CreateStudentUseCase(input_dto=CreateStudentInput(name='João'))
        use_case.run()
        assert use_case.output_dto.name == 'João'
        assert Student.objects.filter(id=use_case.output_dto.id).exists()

    def test_create_multiple_students(self):
        uc1 = CreateStudentUseCase(input_dto=CreateStudentInput(name='João'))
        uc1.run()
        uc2 = CreateStudentUseCase(input_dto=CreateStudentInput(name='Maria'))
        uc2.run()
        assert Student.objects.count() == 2
