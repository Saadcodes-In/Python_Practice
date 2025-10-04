# multiple if statements

Salary = int(input("Enter your monthly salary :"))
# if statement no : 01
if(Salary%2==0):
    print("salary is even")
 
# if statement no : 2

if(Salary>=15000): 
    print("Your salary is decent ")


elif(Salary<0):
    print("your are entering wrong number ")


elif(Salary==0):
    print("Your salary is below a normal person salary")

else:
    print("click the link for job")

print( 'end of the program')
 