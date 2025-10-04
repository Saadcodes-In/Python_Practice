math = int(input("Enter marks of math :"))
english = int(input("Enter marks of english:"))
computer = int(input("Enter marks of computer:"))

total_percetage = (100*(math + english + computer))/300

print(total_percetage)
if(total_percetage>=40 and math>=33 and computer>=33 and english>=33):
    print("The student has passed the exam|")


else:
    print("The student has failed in exam")
