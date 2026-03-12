"""Enrollment management module."""


class EnrollmentManager:
    """Manages student enrollments across courses."""

    def __init__(self):
        self.students = {}  # {student_id: Student}
        self.courses = {}  # {course_id: Course}

    def add_student(self, student):
        """Add a student to the system."""
        if student.student_id not in self.students:
            self.students[student.student_id] = student
            return True
        return False

    def add_course(self, course):
        """Add a course to the system."""
        if course.course_id not in self.courses:
            self.courses[course.course_id] = course
            return True
        return False

    def enroll_student(self, student_id, course_id):
        """Enroll a student in a course."""
        if student_id not in self.students or course_id not in self.courses:
            return False

        student = self.students[student_id]
        course = self.courses[course_id]

        if course.add_student(student):
            student.enroll(course)
            return True
        return False

    def set_grade(self, student_id, course_id, grade):
        """Set grade for a student in a course."""
        if course_id in self.courses:
            return self.courses[course_id].set_grade(student_id, grade)
        return False

    def get_student_summary(self, student_id):
        """Get summary of student's enrollments."""
        if student_id not in self.students:
            return None

        student = self.students[student_id]
        enrolled = [c for c in student.enrolled_courses]
        return {
            'student': student,
            'courses': enrolled,
            'count': len(enrolled)
        }

    def get_course_summary(self, course_id):
        """Get summary of course enrollments."""
        if course_id not in self.courses:
            return None

        course = self.courses[course_id]
        return {
            'course': course,
            'enrolled_count': course.get_enrolled_count(),
            'average': course.calculate_average()
        }

    def get_all_students(self):
        """Get all students."""
        return list(self.students.values())

    def get_all_courses(self):
        """Get all courses."""
        return list(self.courses.values())

    def filter_students_by_type(self, student_type):
        """Filter students by type using comprehension."""
        return [s for s in self.students.values()
                if student_type.lower() in s.get_student_type().lower()]

    def get_courses_above_average(self, threshold):
        """Get courses with average above threshold."""
        return [c for c in self.courses.values()
                if c.calculate_average() >= threshold]

    def delete_student(self, student_id):
        """Delete a student from the system."""
        if student_id in self.students:
            student = self.students[student_id]
            # Remove student from all enrolled courses
            for course in self.courses.values():
                if student_id in course.enrolled_students:
                    del course.enrolled_students[student_id]
            del self.students[student_id]
            return True
        return False

    def delete_course(self, course_id):
        """Delete a course from the system."""
        if course_id in self.courses:
            course = self.courses[course_id]
            # Remove course from all enrolled students
            for student in self.students.values():
                if course in student.enrolled_courses:
                    student.enrolled_courses.remove(course)
            del self.courses[course_id]
            return True
        return False

    def update_student(self, student_id, **kwargs):
        """Update student information."""
        if student_id not in self.students:
            return False
        student = self.students[student_id]
        if 'name' in kwargs and kwargs['name']:
            student._name = kwargs['name']
        if 'email' in kwargs and kwargs['email']:
            student._email = kwargs['email']
        return True

    def update_course(self, course_id, **kwargs):
        """Update course information."""
        if course_id not in self.courses:
            return False
        course = self.courses[course_id]
        if 'name' in kwargs and kwargs['name']:
            course._name = kwargs['name']
        if 'instructor' in kwargs and kwargs['instructor']:
            course._instructor = kwargs['instructor']
        return True

    def delete_student(self, student_id):
        """Delete a student from the system."""
        if student_id in self.students:
            student = self.students[student_id]
            # Remove student from all enrolled courses
            for course in self.courses.values():
                if student_id in course.enrolled_students:
                    del course.enrolled_students[student_id]
            del self.students[student_id]
            return True
        return False

    def delete_course(self, course_id):
        """Delete a course from the system."""
        if course_id in self.courses:
            course = self.courses[course_id]
            # Remove course from all enrolled students
            for student in self.students.values():
                if course in student.enrolled_courses:
                    student.enrolled_courses.remove(course)
            del self.courses[course_id]
            return True
        return False

    def update_student(self, student_id, **kwargs):
        """Update student information."""
        if student_id not in self.students:
            return False
        student = self.students[student_id]
        if 'name' in kwargs and kwargs['name']:
            student._name = kwargs['name']
        if 'email' in kwargs and kwargs['email']:
            student._email = kwargs['email']
        return True

    def update_course(self, course_id, **kwargs):
        """Update course information."""
        if course_id not in self.courses:
            return False
        course = self.courses[course_id]
        if 'name' in kwargs and kwargs['name']:
            course._name = kwargs['name']
        if 'instructor' in kwargs and kwargs['instructor']:
            course._instructor = kwargs['instructor']
        return True
