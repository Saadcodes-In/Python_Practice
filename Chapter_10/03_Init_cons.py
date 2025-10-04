class employee:
    language = 'Urdu'
    Salary = 2400000
    
    def __init__(self,name,salary,language):
        print("i am creating an object!")
        self.name = name
        self.Salary = salary
        self.language = language
          
saad = employee('saad',3424,'hindko')
print(saad.name,saad.language,saad.Salary)