# Using the Generators

n = int(input("give a number:"))
def fibonacchi_num(n):
    a , b = 0 , 1
    while  a <= n:
       yield a
       a , b = b , a+b

for number in fibonacchi_num(n):
    print(number)
        

