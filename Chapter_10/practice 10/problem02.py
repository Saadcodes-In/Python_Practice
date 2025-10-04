


class calculator:
    def __init__(self,n):
        self.n = n
    
    def square(self):
        print(f"The square of {self.n} numbers is: {self.n  * self.n}")
    
    
    def cube(self):
        print(f"The cube of {self.n} numbers is: {self.n  * self.n * self.n}")
    
    
    def square_root(self):
        print(f"The square root  of {self.n} numbers is: {self.n**1/2}")

c = calculator(5)
c.cube()
c.square()
c.square_root()
        