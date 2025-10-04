'''
factorial(5)= 5*4*3*2*1
Factorial(n)= n * (n-1)
'''
n = int(input("Enter a number :"))
 
def factorial(n):
    if(n==1 or n==0):
        return 1
    return n * factorial(n-1)

print(f"The factorial of the number is :{factorial(n)}") 