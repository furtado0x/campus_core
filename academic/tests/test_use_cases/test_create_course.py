import pytest

from academic.application.dtos import CreateCourseInput
from academic.application.use_cases import CreateCourseUseCase
from academic.models import Course


@pytest.mark.django_db
class TestCreateCourseUseCase:
    def test_create_course(self):
        use_case = CreateCourseUseCase(input_dto=CreateCourseInput(name='Matemática'))
        use_case.run()
        assert use_case.output_dto.name == 'Matemática'
        assert Course.objects.filter(id=use_case.output_dto.id).exists()

    def test_create_multiple_courses(self):
        uc1 = CreateCourseUseCase(input_dto=CreateCourseInput(name='Matemática'))
        uc1.run()
        uc2 = CreateCourseUseCase(input_dto=CreateCourseInput(name='Física'))
        uc2.run()
        assert Course.objects.count() == 2
