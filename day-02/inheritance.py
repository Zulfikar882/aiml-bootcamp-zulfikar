class Person :
    def __init__(self,name):
       self.name=name
       return print(f"The Name of person is : {self.name}") 
    def greet(self):
        return print("Greetings From Main Person Class")


p1=Person("Zulfikar")
p1.greet()

class Student (Person):
    def __init__(self, name, roll):
        super().__init__(name)
        self.roll=roll
        print(f"The Rollno is {self.roll}")
    def greet(self):
        print("Greetings From Student Class")

s1=Student("Ahad",20)
s1.greet()
class Teacher(Person):
     def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject
        print(f"subject Of {name} is {self.subject}")
     def greet(self):
            print("Greetings From Teacher Class")
    


T1= Teacher("Parvez","Maths")

T1.greet()

# Position: Student should HAVE a Person, not inherit from Person.
#
# Reason: one human can be a student and a teacher at the same time, and
# roles change over time. If Student inherits from Person, "student" becomes
# what the person IS. If Student holds a Person, "student" is just one role
# that person plays, so the same Person can be used by a Student and a Teacher.
#
# Also, if Person changes later (for example a new field), Student should not
# be affected. With composition, Student only depends on the parts of Person
# it actually uses, so the two stay loosely connected.
#
# Trade-off: composition needs a bit more code (student.person.name instead of
# student.name). I accept that for the flexibility. The code above uses
# inheritance only because the task asks for it.