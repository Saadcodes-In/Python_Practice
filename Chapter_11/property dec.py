class Employee:
    a = 1
     
    @property
    def name(self):
       return self.ename
    
    @name.setter
    def name(self, value):
        self.ename = value
e = Employee()
e.name = "harry"
print(e.name)