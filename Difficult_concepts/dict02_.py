

student_test_number = {}
while True:
    name = input("Enter student name: ")
    if name.lower() == "q":
        break
    
    grades = float(input("Enter Student grades: ".format(name)))
    student_test_number[name] = grades
name = input("Enter student name to view_test number: ")
if name in student_test_number:
    print(f"{name}'s test number are : {student_test_number[name]}")
else:
    print(f"{name} not found")

