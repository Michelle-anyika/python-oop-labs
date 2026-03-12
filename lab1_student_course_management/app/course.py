"""Course module with enrollment management."""


class Course:
    """Course class managing students and grades."""

    _course_count = 0

    def __init__(self, course_id, name, instructor, max_students=30):
        self._course_id = course_id
        self._name = name
        self._instructor = instructor
        self._max_students = max_students
        self._enrolled_students = {}  # {student_id: grade}
        Course._course_count += 1

    @property
    def course_id(self):
        return self._course_id

    @property
    def name(self):
        return self._name

    @property
    def instructor(self):
        return self._instructor

    @property
    def enrolled_students(self):
        return self._enrolled_students

    def add_student(self, student, grade=None):
        """Add student to course."""
        if len(self._enrolled_students) >= self._max_students:
            return False
        self._enrolled_students[student.student_id] = grade
        return True

    def set_grade(self, student_id, grade):
        """Set grade for a student."""
        if student_id in self._enrolled_students:
            self._enrolled_students[student_id] = grade
            return True
        return False

    def calculate_average(self):
        """Calculate average grade for course."""
        grades = [g for g in self._enrolled_students.values() if g is not None]
        return sum(grades) / len(grades) if grades else 0.0

    def get_enrolled_count(self):
        """Get number of enrolled students."""
        return len(self._enrolled_students)

    @classmethod
    def get_course_count(cls):
        """Get total number of courses created."""
        return cls._course_count

    @staticmethod
    def is_passing_grade(grade):
        """Check if grade is passing (>= 60)."""
        return grade >= 60 if grade is not None else False

    def __repr__(self):
        return f"Course(id={self._course_id}, name={self._name}, students={self.get_enrolled_count()})"

    def __eq__(self, other):
        if isinstance(other, Course):
            return self._course_id == other._course_id
        return False
