# Name: Cagampan, Rhamsus Joshua C.
# Section: IV-BSIT C
# Activity: P5 - Student Information File System
# Date: November 30, 2026

import csv
from pathlib import Path

STUDENTS_FILE = Path(__file__).with_name("students.txt")


def load_students():
    students = []
    try:
        with open(STUDENTS_FILE, "r", newline="", encoding="utf-8") as file:
            for line_number, row in enumerate(csv.reader(file, delimiter="|"), start=1):
                if len(row) != 4:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                try:
                    average = float(row[3])
                except ValueError:
                    print(f"Skipping record with an invalid average on line {line_number}.")
                    continue
                if not row[0].strip() or not row[1].strip() or not row[2].strip():
                    print(f"Skipping incomplete record on line {line_number}.")
                    continue
                students.append(
                    {
                        "student_id": row[0].strip(),
                        "full_name": row[1].strip(),
                        "course_section": row[2].strip(),
                        "average": average,
                    }
                )
    except FileNotFoundError:
        return []
    except OSError as error:
        print(f"Could not read {STUDENTS_FILE}: {error}")
        raise
    return students


def save_students(students):
    with open(STUDENTS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, delimiter="|")
        for student in students:
            writer.writerow(
                (
                    student["student_id"],
                    student["full_name"],
                    student["course_section"],
                    f"{student['average']:.2f}",
                )
            )


def find_student(students, student_id):
    for student in students:
        if student["student_id"].casefold() == student_id.casefold():
            return student
    return None


def read_student_details():
    student_id = input("Student ID: ").strip()
    full_name = input("Full name: ").strip()
    course_section = input("Course/section: ").strip()
    try:
        average = float(input("General average (0-100): ").strip())
    except ValueError:
        print("Invalid average. Enter a number from 0 to 100.")
        return None

    if not student_id or not full_name or not course_section:
        print("Student ID, name, and course/section cannot be empty.")
        return None
    if not 0 <= average <= 100:
        print("General average must be between 0 and 100.")
        return None
    return {
        "student_id": student_id,
        "full_name": full_name,
        "course_section": course_section,
        "average": average,
    }


def add_student(students):
    student = read_student_details()
    if student is None:
        return
    if find_student(students, student["student_id"]):
        print("A student with that ID already exists.")
        return

    students.append(student)
    try:
        save_students(students)
    except OSError as error:
        students.pop()
        print(f"Could not save the new record: {error}")
    else:
        print("Student record saved.")


def display_students(students):
    if not students:
        print("No student records found.")
        return
    print("\nStudent records")
    for student in students:
        print(
            f"{student['student_id']} | {student['full_name']} | "
            f"{student['course_section']} | {student['average']:.2f}"
        )


def search_student(students):
    student_id = input("Enter the student ID to search: ").strip()
    student = find_student(students, student_id)
    if student is None:
        print("Student not found.")
        return
    print(
        f"{student['student_id']} | {student['full_name']} | "
        f"{student['course_section']} | {student['average']:.2f}"
    )


def update_student(students):
    student_id = input("Enter the student ID to update: ").strip()
    student = find_student(students, student_id)
    if student is None:
        print("Student not found.")
        return

    print("Enter the updated information:")
    updated = read_student_details()
    if updated is None:
        return
    existing = find_student(students, updated["student_id"])
    if existing is not None and existing is not student:
        print("A different student already uses that ID.")
        return

    old_record = student.copy()
    student.update(updated)
    try:
        save_students(students)
    except OSError as error:
        student.update(old_record)
        print(f"Could not save the updated record: {error}")
    else:
        print("Student record updated and saved.")


def show_menu():
    print("\nStudent Information File System")
    print("1. Add student")
    print("2. Display all students")
    print("3. Search by student ID")
    print("4. Update student information")
    print("5. Exit")


def main():
    try:
        students = load_students()
    except OSError:
        return
    print(f"Loaded {len(students)} student record(s).")

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Select a number from 1 to 5.")


if __name__ == "__main__":
    main()
