class programmer:
    company = "Microsoft"
     
    def __init__(self,name,language,salary):
       self.name = name
       self.language = language
       self.salary = salary  
    @staticmethod
    def greet():
        print("Hello,Good Morning")
    
saad = programmer("saad","python",42343)
saad.greet()
print(saad.name,saad.language,saad.salary,saad.company) 



