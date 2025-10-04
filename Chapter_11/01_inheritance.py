class employee:
    comapny  = 'devsinc.pk'
    name = "Saad"
    def show(self):
        print("The name of the employee is{self.name}")

class programmer(employee):
    company  = 'devsinc'
    name = "hamza"
    

a = employee()
b = programmer()
a.show()
    