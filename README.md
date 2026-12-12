# Attendance Management System

## About the Project
The Attendance Management System is a beginner-friendly Python project designed to manage student attendance efficiently. It allows users to record daily attendance, update attendance records, view student details, and generate attendance reports.

The system supports three attendance statuses: Present, Absent, and Late.

## Features
- **Add Student Attendance:** Enter student name, month, and daily attendance.
- **Multiple Students:** Maintain attendance records for multiple students.
- **View All Attendance:** Display attendance records of all students.
- **Update Attendance:** Modify previously entered attendance for any day.
- **Generate Attendance Report:** Calculate attendance statistics for individual students.
- **Attendance Percentage:** Calculate attendance percentage automatically.
- **Eligibility Checker:** Check whether a student meets the minimum 75% attendance requirement.
- **Late Attendance:** Late attendance is counted as half a present day.

## Technologies Used
- Python 3
- Lists
- Dictionaries
- Loops
- Conditional Statements
- String Methods
- User Input
- List Methods

## How to Run the Project

1. Install Python on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code or any Python editor.
4. Run the Python file:

```bash
python attendance.py
```

## Attendance Calculation

The system calculates attendance using the following formula:

**Effective Attendance = Present Days + (Late Days × 0.5)**

**Attendance Percentage = (Effective Attendance / Total Days) × 100**

A student with 75% or more attendance is considered Eligible.

## Sample Output

```text
===== ATTENDANCE MANAGEMENT SYSTEM =====

1. Add Student Attendance
2. View All Attendance
3. Update Attendance
4. Generate Attendance Report
5. Exit
```

## Future Improvements
- Save attendance records permanently using file handling.
- Add student ID or roll number.
- Generate monthly attendance summaries.
- Add a feature to delete student records.

## Learning Outcome
Through this project, I practised Python fundamentals, including lists, dictionaries, loops, conditional statements, and data management.

This project helped me understand how Python can be used to develop simple real-world management systems.

---
Author
**Riddhi Deshmukh**
