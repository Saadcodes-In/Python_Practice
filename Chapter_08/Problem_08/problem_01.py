n1 = int(input("Enter the first number:"))
n2 = int(input("Enter the second number:"))
n3 = int(input("Enter the third number:"))

def great():
    if(n1>n2 and n1>n3):
        return n1
    if(n2>n1 and n2>n3):
        return n2
    if(n3>n1 and n3>n2):
        return n3
    

print(great())
    