from dis import show_code


class employee:
    a = 1
    # The class method is used to get the class attribute
    @classmethod
    def show(cls):
        print(f"The class attribute value is {cls.a}")
    
e = employee()
e.a = 45
e.show()