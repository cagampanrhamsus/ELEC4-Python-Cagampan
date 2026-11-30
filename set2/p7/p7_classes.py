# Name: Cagampan, Rhamsus Joshua C.
# Section: IV-BSIT C
# Activity: P7 - Student Management System with Classes
# Date: November 30, 2026


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = None
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, grade):
        if not isinstance(grade, (int, float)) or isinstance(grade, bool):
            raise ValueError("Grade must be a number from 0 to 100.")
        if not 0 <= grade <= 100:
            raise ValueError("Grade must be between 0 and 100.")
        self.__grade = float(grade)

    def update_information(self, name=None, grade=None):
        if name is not None and not name.strip():
            raise ValueError("Student name cannot be empty.")
        if grade is not None:
            self.set_grade(grade)
        if name is not None:
            self.name = name.strip()

    def display(self):
        print(
            f"{self.student_id} | {self.name} | "
            f"General average: {self.get_grade():.2f}"
        )


class Subject:
    def __init__(self, code, name, teacher):
        self.code = code
        self.name = name
        self.teacher = teacher

    def display(self):
        print(f"{self.code}: {self.name} (Teacher: {self.teacher})")


class Section:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):
        print(f"\nSection {self.name}")
        self.subject.display()
        for student in self.students:
            student.display()


def main():
    programming = Subject("IT101", "Introduction to Programming", "Sir Fajardo")
    section = Section("IV-BSIT C", programming)

    students = [
        Student("1", "Rhamsus Cagampan", 92.5),
        Student("4", "John Angelo De Vera", 88.75),
        Student("3", "Kevin Vila", 95.0),
    ]
    for student in students:
        section.add_student(student)

    students[1].update_information(name="Adrian Manangan", grade=91.0)
    section.list_students()


if __name__ == "__main__":
    main()
