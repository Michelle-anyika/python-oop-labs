# Student Course Management System

A console-based application for managing students, courses, and enrollments.

## Features

- **Student Management**: Add regular, undergraduate, and graduate students
- **Course Management**: Create courses with enrollment limits
- **Enrollment System**: Enroll students and track grades
- **Reporting**: Generate various reports with polymorphic behavior
- **OOP Design**: Inheritance, encapsulation, ABCs, and polymorphism

## Setup

1. Create virtual environment:
```bash
python -m venv venv
```

2. Activate virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
python main.py
```

## Project Structure

- `student.py` - Student classes with inheritance
- `course.py` - Course class with grade management
- `enrollment.py` - Enrollment manager
- `reports.py` - Abstract report classes
- `main.py` - CLI interface

## Key OOP Concepts Demonstrated

- **Inheritance**: Undergraduate and Graduate extend Student
- **Encapsulation**: Properties with private attributes
- **Polymorphism**: Different report types, student types
- **ABCs**: Abstract Report base class
- **Magic Methods**: __repr__, __eq__
- **Class/Static Methods**: Course statistics
