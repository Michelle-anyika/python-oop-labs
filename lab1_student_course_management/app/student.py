"""Student module with inheritance and encapsulation."""


class Student:
    """Base Student class."""

    def __init__(self, student_id, name, email):
        self._student_id = student_id
        self._name = name
        self._email = email
        self._enrolled_courses = []

    @property
    def student_id(self):
        return self._student_id

    @property
    def name(self):
        return self._name

    @property
    def email(self):
        return self._email

    @property
    def enrolled_courses(self):
        return self._enrolled_courses

    def enroll(self, course):
        """Enroll student in a course."""
        if course not in self._enrolled_courses:
            self._enrolled_courses.append(course)
            return True
        return False

    def get_student_type(self):
        """Return student type."""
        return "Regular"

    def __repr__(self):
        return f"Student(id={self._student_id}, name={self._name}, type={self.get_student_type()})"

    def __eq__(self, other):
        if isinstance(other, Student):
            return self._student_id == other._student_id
        return False


class Undergraduate(Student):
    """Undergraduate student with year level."""

    def __init__(self, student_id, name, email, year):
        super().__init__(student_id, name, email)
        self._year = year

    @property
    def year(self):
        return self._year

    def get_student_type(self):
        return f"Undergraduate (Year {self._year})"


class Graduate(Student):
    """Graduate student with research area."""

    def __init__(self, student_id, name, email, research_area):
        super().__init__(student_id, name, email)
        self._research_area = research_area

    @property
    def research_area(self):
        return self._research_area

    def get_student_type(self):
        return f"Graduate ({self._research_area})"
