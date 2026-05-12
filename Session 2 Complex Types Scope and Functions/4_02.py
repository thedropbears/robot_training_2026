class Student:
    name = ""
    score = 0
    year = 0

student1 = Student()

student1.name = "Alex"
student1.score = 85
student1.year = 11

student2 = Student()

student2.name = "Sam"
student2.score = 92
student2.year = 12


def evaluate_student(student):
  print("Student: ", student.name)
  print("Year: ", student.year)
  
  print("Current Score: ", student.score)

  if student.score < 50:
    print("Student Needs support")
  elif student.score < 65:
    print("Student has a passing grade")
  elif student.score < 75:
    print("Student is doing well")
  else:
    print("Student is exceptional!")


evaluate_student(student1)
evaluate_student(student2)