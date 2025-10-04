

student_grades = {
    "Saad" : 90,
    "Hamza" : 99,
    "Tayyab Atta" : 89,

}
for student, grades in student_grades.items():
    print(f"{student} : {grades}")
student_grades["Abubakar"] = 99
student_grades["Safiullah"] = 100
# del student_grades["Saad"]
if "Saad" in student_grades:
    print(f"\n\t\t Saad's Grade:",student_grades["Saad"],"\n")
else:
    print("Student Saad not found \n")
print(student_grades)
