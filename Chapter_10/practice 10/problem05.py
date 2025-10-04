class Train:
    
    def __init__(self ,name,  seats, destination):
        self.name = name
        self.seats = seats
        self.destination = destination
    
t = Train("Ammar",45,"Haripur")
print(f"The name of passenger is: {t.name} \n NO. of Seats \t {t.seats} \n The destination is {t.destination}")

    
