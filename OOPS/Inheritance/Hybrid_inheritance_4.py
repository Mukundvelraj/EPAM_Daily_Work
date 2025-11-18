"""Create a system for an education platform: User class stores common user info 
(name, email).  Instructor and Student both inherit from User. TeachingAssistant inherits 
from both Instructor and Student. """
 
class User: 
    def __init__(self, name, email): 
        self.name = name 
        self.email = email 
 
 
class Instructor(User): 
    def __init__(self, name, email, subject): 
        User.__init__(self, name, email) 
        self.subject = subject 
        print(f"Instructor: {self.name} | Email: {self.email}") 
         
    def instructor_role(self): 
        print(f"\nThe {self.name} instructs students about {self.subject}") 
 
 
class Student(User): 
    def __init__(self, name, email, course): 
        User.__init__(self, name, email) 
        self.course = course 
     
    def attend_class(self): 
        print(f"\nThe {self.name} attended the {self.course} course") 
 
 
class TeachingAssistant(Instructor, Student): 
    def __init__(self, name, email, subject, course): 
        Instructor.__init__(self, name, email, subject) 
        Student.__init__(self, name, email, course) 
        self.instructor_role() 
        self.attend_class() 
        print(f"\nTeachingAssistant {self.name} assists in {self.course} and teaches {self.subject}") 
         
    def show_roles(self): 
        print(f"\nRole Summary for {self.name} ") 
        self.instructor_role() 
        self.attend_class() 
 
 
T1 = TeachingAssistant("Mukund", "abc@mail", "CS", "Engineering") 
T2 = TeachingAssistant("Geetha", "cbc@mail", "EC", "Engineering") 
 
checks = [T1, T2] 
for check in checks: 
    check.show_roles() 