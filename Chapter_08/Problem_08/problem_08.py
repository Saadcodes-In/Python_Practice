n = int(input("Enter the number"))
def table(n):
    if(n==0):
        return
    for i in range(1,11):
        print(f"{n} * {i} = {(n*i)}")
    
table(n)
