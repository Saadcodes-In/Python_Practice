from random import randint

class Train:

    def __init__(saad, trainNo):
        saad.trainNo = trainNo
# By changing the self parameter everything remains the same
    def book(slf, fro, to):
        print(f"Ticket is booked in train no: {slf.trainNo} from {fro} to {to}") 
# But self is used to improve the readability
    def getStatus(self):
        print(f"Train no: {self.trainNo} is running on time") 

    def getFare(self, fro, to):
        print(f"Ticket fare in train no: {self.trainNo} from {fro} to {to} is {randint(222, 5555)}")  


t = Train(12399)
t.book("karachi", "islamabad")
t.getStatus()
t.getFare("karachi", "islamabad")