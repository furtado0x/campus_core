import pytest
from django.db import IntegrityError

from academic.models import Student, Course, Enrollment, Grade


@pytest.mark.django_db
class TestStudent:
    def test_create_student(self):
        student = Student.objects.create(name='João')
        assert student.name == 'João'
        assert student.id is not None


@pytest.mark.django_db
class TestCourse:
    def test_create_course(self):
        course = Course.objects.create(name='Matemática')
        assert course.name == 'Matemática'
        assert course.id is not None


@pytest.mark.django_db
class TestEnrollment:
    def test_create_enrollment(self):
        student = Student.objects.create(name='João')
        course = Course.objects.create(name='Matemática')
        enrollment = Enrollment.objects.create(student=student, course=course)
        assert enrollment.student == student
        assert enrollment.course == course

    def test_unique_constraint(self):
        student = Student.objects.create(name='João')
        course = Course.objects.create(name='Matemática')
        Enrollment.objects.create(student=student, course=course)
        with pytest.raises(IntegrityError):
            Enrollment.objects.create(student=student, course=course)


@pytest.mark.django_db
class TestGrade:
    def test_create_grade(self):
        student = Student.objects.create(name='João')
        course = Course.objects.create(name='Matemática')
        enrollment = Enrollment.objects.create(student=student, course=course)
        grade = Grade.objects.create(enrollment=enrollment, value=85)
        assert grade.value == 85
        assert grade.enrollment == enrollment
