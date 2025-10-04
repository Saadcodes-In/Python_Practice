class employee:
    comapny  = 'devsinc.pk'
    name = "Saad"
    def show(self):
        print("The name of the employee is{self.name}")
class coder:
    language = "hindko"
    def hide(self):
     print(f'The name of the languge is {self.language}')

class programmer(employee,coder):
    company  = 'devsinc'
    name = "hamza"
    

a = employee()
b = programmer()
b.hide()