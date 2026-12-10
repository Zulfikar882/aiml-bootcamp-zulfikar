class student:
    def __init__(self,name,roll):
        self.roll=roll
        self.name=name
        self.marks=[]

    def add_marks(self, score):
            self.marks.append(score)
    def average(self):
                 if not self.marks:
                        return 0
                 return sum(self.marks)/len(self.marks)
    def highest (self):
           return max(self.marks)
    def lovest (self):
           return min(self.marks)

s1= student("Zulfikar",55)
s1.add_marks(20)
s1.add_marks(54)
s1.add_marks(30)
print(s1.average())
print(s1.highest())
print(s1.lovest())
print(f"The Student 1 Average is { s1.average()}")


s2= student("Ahad",40)
s2.add_marks(33)
s2.add_marks(22)
s2.add_marks(45)
print(f"The Student 2 Average is { s2.average()}")


s3= student("Zulfikar",59)
s3.add_marks(50)
s3.add_marks(68)
s3.add_marks(70)
print(f"The Student 3 Average is { s3.average()}")
print(s3.average())

