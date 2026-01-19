class DomainException(Exception):
    pass


class StudentException(DomainException):
    pass


class StudentNotFoundException(StudentException):
    pass


class CourseException(DomainException):
    pass


class CourseNotFoundException(CourseException):
    pass


class EnrollmentException(DomainException):
    pass


class DuplicateEnrollmentException(EnrollmentException):
    pass


class StudentNotEnrolledException(EnrollmentException):
    pass


class GradeException(DomainException):
    pass


class InvalidGradeInputException(GradeException):
    pass


class GradeOutOfRangeException(GradeException):
    pass


class InvalidLetterGradeException(GradeException):
    pass
