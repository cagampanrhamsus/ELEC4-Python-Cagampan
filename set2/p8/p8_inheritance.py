# Name: Cagampan, Rhamsus Joshua C.
# Section: IV-BSIT C
# Activity: P8 - Inheritance and Polymorphism
# Date: November 30, 2026


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name}, and I am {self.age} years old.")


class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    def introduce(self):
        print(
            f"I am student {self.name}, ID {self.student_id}, "
            f"studying {self.course}."
        )


class Teacher(Person):
    def __init__(self, name, age, subject, years_experience):
        super().__init__(name, age)
        self.subject = subject
        self.years_experience = years_experience

    def introduce(self):
        print(
            f"I am teacher {self.name}, I teach {self.subject}, "
            f"and have {self.years_experience} years of experience."
        )


def main():
    people = [
        Student("Rhamsus Cagampan", 19, "1", "Information Technology"),
        Teacher("Sir Fajardo", 34, "Programming", 8),
        Student("Aaron Legayo", 20, "2", "Computer Science"),
    ]
    for person in people:
        person.introduce()


if __name__ == "__main__":
    main()


# Student and Teacher inherit the shared name and age attributes from Person by calling super().__init__().
# Each child class adds its own attributes and overrides introduce() with a role-specific message.
# The people list contains instances of both child classes.
# Calling introduce() in one loop runs the matching implementation for each object's actual class, demonstrating polymorphism.
