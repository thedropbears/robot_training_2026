student_name = "Alex"
student_score = 85
student_year = 11

student2_name = "Sam"
student2_score = 92
student2_year = 12

def evaluate_student(name, score, year):
  print("Student: ", name)
  print("Year: ", year)
  
  print("Current Score: ", score)

  if score < 50:
    print("Student Needs support")
  elif score < 65:
    print("Student has a passing grade")
  elif score < 75:
    print("Student is doing well")
  else:
    print("Student is exceptional!")


evaluate_student(student_name, student_score, student_year)
evaluate_student(student2_name, student2_score, student_year)

