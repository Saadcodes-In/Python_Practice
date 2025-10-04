


def main():
    get_student_info()

def get_student_info():
    
    student = {}
    name = input("Name: ")
    house = input("House: ")
    print({"name" : name, "house":house })
    print(f"{name} from {house}")
main()