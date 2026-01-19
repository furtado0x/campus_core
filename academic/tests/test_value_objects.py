import pytest

from academic.domain.exceptions import GradeOutOfRangeException, InvalidLetterGradeException
from academic.domain.value_objects.grade_value import GradeValue


class TestGradeValue:
    def test_create_valid_grade(self):
        grade = GradeValue(numeric=85)
        assert grade.numeric == 85

    def test_grade_out_of_range_negative(self):
        with pytest.raises(GradeOutOfRangeException):
            GradeValue(numeric=-1)

    def test_grade_out_of_range_above_100(self):
        with pytest.raises(GradeOutOfRangeException):
            GradeValue(numeric=101)

    def test_boundary_grades(self):
        assert GradeValue(numeric=0).numeric == 0
        assert GradeValue(numeric=100).numeric == 100

    @pytest.mark.parametrize('numeric,expected_letter', [
        (100, 'A+'),
        (97, 'A+'),
        (96, 'A'),
        (93, 'A'),
        (92, 'A-'),
        (90, 'A-'),
        (89, 'B+'),
        (87, 'B+'),
        (86, 'B'),
        (83, 'B'),
        (82, 'B-'),
        (80, 'B-'),
        (79, 'C+'),
        (77, 'C+'),
        (76, 'C'),
        (73, 'C'),
        (72, 'C-'),
        (70, 'C-'),
        (69, 'D'),
        (60, 'D'),
        (59, 'F'),
        (0, 'F'),
    ])
    def test_to_letter(self, numeric, expected_letter):
        grade = GradeValue(numeric=numeric)
        assert grade.to_letter() == expected_letter

    @pytest.mark.parametrize('letter,expected_numeric', [
        ('A+', 100),
        ('A', 96),
        ('A-', 92),
        ('B+', 89),
        ('B', 86),
        ('B-', 82),
        ('C+', 79),
        ('C', 76),
        ('C-', 72),
        ('D', 69),
        ('F', 59),
    ])
    def test_from_letter(self, letter, expected_numeric):
        grade = GradeValue.from_letter(letter)
        assert grade.numeric == expected_numeric

    def test_from_letter_case_insensitive(self):
        assert GradeValue.from_letter('a+').numeric == 100
        assert GradeValue.from_letter('b-').numeric == 82

    def test_from_letter_invalid(self):
        with pytest.raises(InvalidLetterGradeException):
            GradeValue.from_letter('E')

    def test_immutability(self):
        grade = GradeValue(numeric=85)
        with pytest.raises(AttributeError):
            grade.numeric = 90
