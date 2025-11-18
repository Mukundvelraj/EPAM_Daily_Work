"""Build a School system with Teacher and Student classes. 
Implement functionality for assigning teachers to classes and recording student marks.
"""

class Teacher:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject

    def assign(self, class_name):
        print(f"{self.name} teaches {self.subject} in {class_name}")

class Student:
    def __init__(self, name):
        self.name = name
        self.marks = {}

    def add_marks(self, subject, mark):
        self.marks[subject] = mark

    def show_marks(self):
        print(f"\nMarks of {self.name}:")
        for subject, mark in self.marks.items():
            print(f"{subject}: {mark}")


teacher1 = Teacher("Mr. Ramesh", "Maths")
teacher1.assign("Class 10")

student1 = Student("Mukund")
student1.add_marks("Maths", 80)
student1.add_marks("Science", 95)

student2 = Student("Velraj")
student2.add_marks("Maths", 85)
student2.add_marks("Science", 90)

student1.show_marks()
print("-" * 45)
student2.show_marks()