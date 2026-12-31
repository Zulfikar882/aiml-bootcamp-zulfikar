# class student():
#   def __init__(self,name,roll_no):
#     self.name=name
#     self.roll=roll_no

# s1=student("Zulfikar",90)

# print(s1)  # output : <__main__.student object at 0x0000024C0AFCFF90>




class student():
  def __init__(self,name,roll_no):
    self.name=name
    self.roll=roll_no
  def __str__(self):
    return f"THe name Of Student is {self.name} and roll no is {self.roll}"
  def __repr__(self):
    return f"student(name={self.name}, roll={self.roll})"

s1=student("Zulfikar",90)
print(s1)  # output : <__main__.student object at 0x0000024C0AFCFF90>

print(repr(s1))

s2 = student("Ahad",40)

students=[s1,s2]
print(students)