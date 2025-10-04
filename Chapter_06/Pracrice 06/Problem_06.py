# 90 – 100 => Ex
# 80 – 90 => A
# 70 – 80 => B
# 60 – 70 =>C
# 50 – 60 => D
# <50 => F
marks = int(input("Enter your total marks: "))

if(marks>=90):
    print("The student has Ex grade")

elif(marks>=80 and marks<90):
    print("The student has A grade ")


elif(marks>=70 and marks<80):
    print("The student has B grade ")


elif(marks>=60 and marks<70):
    print("The student has C grade ")


elif(marks>=50 and marks<60):
    print("The student has D grade ")


else:
    print("The student has failed the Exam")

print("Thanks for coming")