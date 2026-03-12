"""Student Course Management System - Main CLI Application."""

from student import Student, Undergraduate, Graduate
from course import Course
from enrollment import EnrollmentManager
from reports import StudentReport, CourseReport, SummaryReport


def display_menu():
    """Display main menu."""
    print("\n" + "=" * 50)
    print("Student Course Management System")
    print("=" * 50)
    print("1. Add Student")
    print("2. Add Course")
    print("3. Enroll Student in Course")
    print("4. Set Grade")
    print("5. Update Student")
    print("6. Update Course")
    print("7. Delete Student")
    print("8. Delete Course")
    print("9. View Student Summary")
    print("10. View Course Summary")
    print("11. View All Students")
    print("12. View All Courses")
    print("13. Generate Reports")
    print("0. Exit")
    print("=" * 50)


def add_student(manager):
    """Add a new student."""
    print("\nAdd Student (type 'back' to cancel)")

    student_id = input("Student ID: ").strip()
    if student_id.lower() == 'back':
        print("Operation cancelled.")
        return
    if not student_id:
        print("✗ Registration failed! Student ID is required.")
        return

    name = input("Name: ").strip()
    if name.lower() == 'back':
        print("Operation cancelled.")
        return
    if not name:
        print("✗ Registration failed! Name is required.")
        return

    email = input("Email: ").strip()
    if email.lower() == 'back':
        print("Operation cancelled.")
        return
    if not email:
        print("✗ Registration failed! Email is required.")
        return

    print("Student Type: 1) Regular 2) Undergraduate 3) Graduate")
    choice = input("Choice: ").strip()
    if choice.lower() == 'back':
        print("Operation cancelled.")
        return

    if choice == "2":
        year = input("Year (1-4): ").strip()
        if year.lower() == 'back':
            print("Operation cancelled.")
            return
        if not year:
            print("✗ Registration failed! Year is required for undergraduate students.")
            return
        student = Undergraduate(student_id, name, email, year)
    elif choice == "3":
        research = input("Research Area: ").strip()
        if research.lower() == 'back':
            print("Operation cancelled.")
            return
        if not research:
            print("✗ Registration failed! Research area is required for graduate students.")
            return
        student = Graduate(student_id, name, email, research)
    else:
        student = Student(student_id, name, email)

    if manager.add_student(student):
        print(f"✓ Student {name} added successfully!")
    else:
        print("✗ Student ID already exists!")


def add_course(manager):
    """Add a new course."""
    print("\nAdd Course (type 'back' to cancel)")

    course_id = input("Course ID: ").strip()
    if course_id.lower() == 'back':
        print("Operation cancelled.")
        return
    if not course_id:
        print("✗ Registration failed! Course ID is required.")
        return

    name = input("Course Name: ").strip()
    if name.lower() == 'back':
        print("Operation cancelled.")
        return
    if not name:
        print("✗ Registration failed! Course name is required.")
        return

    instructor = input("Instructor: ").strip()
    if instructor.lower() == 'back':
        print("Operation cancelled.")
        return
    if not instructor:
        print("✗ Registration failed! Instructor name is required.")
        return

    max_students = input("Max Students (default 30): ").strip()
    if max_students.lower() == 'back':
        print("Operation cancelled.")
        return

    max_students = int(max_students) if max_students else 30
    course = Course(course_id, name, instructor, max_students)

    if manager.add_course(course):
        print(f"✓ Course {name} added successfully!")
    else:
        print("✗ Course ID already exists!")


def enroll_student(manager):
    """Enroll student in course."""
    print("\nEnroll Student (type 'back' to cancel)")

    student_id = input("Student ID: ").strip()
    if student_id.lower() == 'back':
        print("Operation cancelled.")
        return
    if not student_id:
        print("✗ Enrollment failed! Student ID is required.")
        return

    course_id = input("Course ID: ").strip()
    if course_id.lower() == 'back':
        print("Operation cancelled.")
        return
    if not course_id:
        print("✗ Enrollment failed! Course ID is required.")
        return

    if manager.enroll_student(student_id, course_id):
        print("✓ Student enrolled successfully!")
    else:
        print("✗ Enrollment failed! Check IDs or course capacity.")


def set_grade(manager):
    """Set grade for student."""
    print("\nSet Grade (type 'back' to cancel)")

    student_id = input("Student ID: ").strip()
    if student_id.lower() == 'back':
        print("Operation cancelled.")
        return
    if not student_id:
        print("✗ Operation failed! Student ID is required.")
        return

    course_id = input("Course ID: ").strip()
    if course_id.lower() == 'back':
        print("Operation cancelled.")
        return
    if not course_id:
        print("✗ Operation failed! Course ID is required.")
        return

    grade_input = input("Grade (0-100): ").strip()
    if grade_input.lower() == 'back':
        print("Operation cancelled.")
        return
    if not grade_input:
        print("✗ Operation failed! Grade is required.")
        return

    try:
        grade = float(grade_input)
        if grade < 0 or grade > 100:
            print("✗ Grade must be between 0 and 100.")
            return
    except ValueError:
        print("✗ Invalid grade! Please enter a number.")
        return

    if manager.set_grade(student_id, course_id, grade):
        status = "Passing" if Course.is_passing_grade(grade) else "Failing"
        print(f"✓ Grade set successfully! Status: {status}")
    else:
        print("✗ Failed to set grade! Check IDs.")


def view_student_summary(manager):
    """View student summary."""
    print("\nView Student Summary (type 'back' to cancel)")
    student_id = input("Student ID: ").strip()

    if student_id.lower() == 'back':
        print("Operation cancelled.")
        return
    if not student_id:
        print("✗ Student ID is required.")
        return

    summary = manager.get_student_summary(student_id)

    if summary:
        student = summary['student']
        courses = summary['courses']
        report = StudentReport(student, courses)
        report.display()
    else:
        print("✗ Student not found!")


def view_course_summary(manager):
    """View course summary."""
    print("\nView Course Summary (type 'back' to cancel)")
    course_id = input("Course ID: ").strip()

    if course_id.lower() == 'back':
        print("Operation cancelled.")
        return
    if not course_id:
        print("✗ Course ID is required.")
        return

    summary = manager.get_course_summary(course_id)

    if summary:
        course = summary['course']
        students = manager.get_all_students()
        report = CourseReport(course, students)
        report.display()
    else:
        print("✗ Course not found!")


def view_all_students(manager):
    """View all students."""
    students = manager.get_all_students()

    if not students:
        print("\nNo students registered.")
        return

    print(f"\n{'=' * 50}")
    print(f"All Students ({len(students)})")
    print(f"{'=' * 50}")
    for student in students:
        print(f"  {student}")


def view_all_courses(manager):
    """View all courses."""
    courses = manager.get_all_courses()

    if not courses:
        print("\nNo courses available.")
        return

    print(f"\n{'=' * 50}")
    print(f"All Courses ({len(courses)})")
    print(f"{'=' * 50}")
    for course in courses:
        print(f"  {course}")


def update_student(manager):
    """Update student information."""
    print("\nUpdate Student (type 'back' to cancel)")

    student_id = input("Student ID: ").strip()
    if student_id.lower() == 'back':
        print("Operation cancelled.")
        return
    if not student_id or student_id not in manager.students:
        print("✗ Student not found!")
        return

    student = manager.students[student_id]
    print(f"Current: {student}")
    print("Leave blank to keep current value")

    name = input(f"New Name [{student.name}]: ").strip()
    if name.lower() == 'back':
        print("Operation cancelled.")
        return

    email = input(f"New Email [{student.email}]: ").strip()
    if email.lower() == 'back':
        print("Operation cancelled.")
        return

    if manager.update_student(student_id, name=name, email=email):
        print("✓ Student updated successfully!")
    else:
        print("✗ Update failed!")


def update_course(manager):
    """Update course information."""
    print("\nUpdate Course (type 'back' to cancel)")

    course_id = input("Course ID: ").strip()
    if course_id.lower() == 'back':
        print("Operation cancelled.")
        return
    if not course_id or course_id not in manager.courses:
        print("✗ Course not found!")
        return

    course = manager.courses[course_id]
    print(f"Current: {course}")
    print("Leave blank to keep current value")

    name = input(f"New Name [{course.name}]: ").strip()
    if name.lower() == 'back':
        print("Operation cancelled.")
        return

    instructor = input(f"New Instructor [{course.instructor}]: ").strip()
    if instructor.lower() == 'back':
        print("Operation cancelled.")
        return

    if manager.update_course(course_id, name=name, instructor=instructor):
        print("✓ Course updated successfully!")
    else:
        print("✗ Update failed!")


def delete_student(manager):
    """Delete a student."""
    print("\nDelete Student (type 'back' to cancel)")

    student_id = input("Student ID: ").strip()
    if student_id.lower() == 'back':
        print("Operation cancelled.")
        return
    if not student_id:
        print("✗ Student ID is required.")
        return

    if student_id in manager.students:
        student = manager.students[student_id]
        confirm = input(f"Delete {student.name}? (yes/no): ").strip().lower()
        if confirm == 'yes':
            if manager.delete_student(student_id):
                print("✓ Student deleted successfully!")
            else:
                print("✗ Delete failed!")
        else:
            print("Operation cancelled.")
    else:
        print("✗ Student not found!")


def delete_course(manager):
    """Delete a course."""
    print("\nDelete Course (type 'back' to cancel)")

    course_id = input("Course ID: ").strip()
    if course_id.lower() == 'back':
        print("Operation cancelled.")
        return
    if not course_id:
        print("✗ Course ID is required.")
        return

    if course_id in manager.courses:
        course = manager.courses[course_id]
        confirm = input(f"Delete {course.name}? (yes/no): ").strip().lower()
        if confirm == 'yes':
            if manager.delete_course(course_id):
                print("✓ Course deleted successfully!")
            else:
                print("✗ Delete failed!")
        else:
            print("Operation cancelled.")
    else:
        print("✗ Course not found!")


def generate_reports(manager):
    """Generate various reports."""
    print("\nReport Options (type 'back' to cancel):")
    print("1. System Summary")
    print("2. Filter Students by Type")
    print("3. Courses Above Average Threshold")

    choice = input("Choice: ").strip()

    if choice.lower() == 'back':
        print("Operation cancelled.")
        return

    if choice == "1":
        report = SummaryReport(manager)
        report.display()
    elif choice == "2":
        student_type = input("Student type (undergraduate/graduate): ").strip()
        if student_type.lower() == 'back':
            print("Operation cancelled.")
            return
        if not student_type:
            print("✗ Student type is required.")
            return
        filtered = manager.filter_students_by_type(student_type)
        print(f"\nFound {len(filtered)} {student_type} students:")
        for student in filtered:
            print(f"  {student}")
    elif choice == "3":
        threshold_input = input("Minimum average grade: ").strip()
        if threshold_input.lower() == 'back':
            print("Operation cancelled.")
            return
        if not threshold_input:
            print("✗ Threshold is required.")
            return
        try:
            threshold = float(threshold_input)
            courses = manager.get_courses_above_average(threshold)
            print(f"\nCourses with average >= {threshold}:")
            for course in courses:
                print(f"  {course} - Avg: {course.calculate_average():.2f}")
        except ValueError:
            print("✗ Invalid threshold! Please enter a number.")


def main():
    """Main application loop."""
    manager = EnrollmentManager()

    # Menu actions mapping
    actions = {
        '1': add_student,
        '2': add_course,
        '3': enroll_student,
        '4': set_grade,
        '5': update_student,
        '6': update_course,
        '7': delete_student,
        '8': delete_course,
        '9': view_student_summary,
        '10': view_course_summary,
        '11': view_all_students,
        '12': view_all_courses,
        '13': generate_reports
    }

    while True:
        display_menu()
        choice = input("Enter choice: ").strip()

        if choice == '0':
            print("\nThank you for using the system. Goodbye!")
            break

        action = actions.get(choice)
        if action:
            try:
                action(manager)
            except Exception as e:
                print(f"✗ Error: {e}")
        else:
            print("✗ Invalid choice! Please try again.")


if __name__ == '__main__':
    main()
