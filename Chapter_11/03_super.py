class employee:
    comapny  = 'devsinc.pk'
    name = "Saad"
    def __init__(self):
       print("construtor of employee")

class coder:
   def __init__(self):
      print("constructor of coder")

class programmer(coder):
   def __init__(self):
      super().__init__()
      print("constructor of programmer")
      
    
    

a = employee()
b = programmer()
c = coder()
# print(b.a)