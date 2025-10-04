class employee:
    def __init__(self,n):
        self.n = n
    
    def __truediv__(self,num):
        return self.n / num.n

n = employee(1)
m = employee(3)
print(n/m)