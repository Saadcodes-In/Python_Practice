



with open("students.csv") as file:
    for student in sorted(file):
        name, house = student.rstrip().split(",")
        print(f"{name} is in {house}")
        
             
         
    
