"""Report generation with Abstract Base Classes."""

from abc import ABC, abstractmethod


class Report(ABC):
    """Abstract base class for reports."""

    @abstractmethod
    def generate(self):
        """Generate report content."""
        pass

    @abstractmethod
    def display(self):
        """Display the report."""
        pass


class StudentReport(Report):
    """Report for individual student."""

    def __init__(self, student, courses):
        self.student = student
        self.courses = courses

    def generate(self):
        """Generate student report data."""
        return {
            'name': self.student.name,
            'id': self.student.student_id,
            'type': self.student.get_student_type(),
            'courses': [c.name for c in self.courses]
        }

    def display(self):
        """Display student report."""
        data = self.generate()
        print(f"\n{'=' * 50}")
        print(f"Student Report: {data['name']}")
        print(f"{'=' * 50}")
        print(f"ID: {data['id']}")
        print(f"Type: {data['type']}")
        print(f"Enrolled Courses ({len(data['courses'])}):")
        for course in data['courses']:
            print(f"  - {course}")


class CourseReport(Report):
    """Report for individual course."""

    def __init__(self, course, students):
        self.course = course
        self.students = students

    def generate(self):
        """Generate course report data."""
        return {
            'name': self.course.name,
            'id': self.course.course_id,
            'instructor': self.course.instructor,
            'enrolled': self.course.get_enrolled_count(),
            'average': self.course.calculate_average()
        }

    def display(self):
        """Display course report."""
        data = self.generate()
        print(f"\n{'=' * 50}")
        print(f"Course Report: {data['name']}")
        print(f"{'=' * 50}")
        print(f"ID: {data['id']}")
        print(f"Instructor: {data['instructor']}")
        print(f"Enrolled Students: {data['enrolled']}")
        print(f"Average Grade: {data['average']:.2f}")


class SummaryReport(Report):
    """Summary report for entire system."""

    def __init__(self, manager):
        self.manager = manager

    def generate(self):
        """Generate summary report data."""
        students = self.manager.get_all_students()
        courses = self.manager.get_all_courses()

        return {
            'total_students': len(students),
            'total_courses': len(courses),
            'avg_enrollment': sum(c.get_enrolled_count() for c in courses) / len(courses) if courses else 0
        }

    def display(self):
        """Display summary report."""
        data = self.generate()
        print(f"\n{'=' * 50}")
        print("System Summary Report")
        print(f"{'=' * 50}")
        print(f"Total Students: {data['total_students']}")
        print(f"Total Courses: {data['total_courses']}")
        print(f"Average Enrollment per Course: {data['avg_enrollment']:.2f}")
