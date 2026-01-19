from academic.application.dtos.student_dto import CreateStudentInput, GetStudentCoursesInput, StudentOutput
from academic.application.dtos.course_dto import CreateCourseInput, GetCourseStudentsInput, CourseOutput
from academic.application.dtos.enrollment_dto import EnrollStudentInput, EnrollmentOutput
from academic.application.dtos.grade_dto import RegisterGradeInput, GetStudentGradesInput, GetStudentAverageInput, GradeOutput
from academic.application.dtos.report_dto import GetStudentReportInput, CourseReportDTO, StudentReportDTO

__all__ = [
    'CreateStudentInput',
    'GetStudentCoursesInput',
    'StudentOutput',
    'CreateCourseInput',
    'GetCourseStudentsInput',
    'CourseOutput',
    'EnrollStudentInput',
    'EnrollmentOutput',
    'RegisterGradeInput',
    'GetStudentGradesInput',
    'GetStudentAverageInput',
    'GradeOutput',
    'GetStudentReportInput',
    'CourseReportDTO',
    'StudentReportDTO',
]
