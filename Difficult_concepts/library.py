class Book:
    def __init__(self, title, author, copies):
        self.title = title
        self.author = author
        self.copies = copies

    def Borrow_book(self):
        print(
            f"The book i want to borrow is {self.title} by {self.author} and i want {self.copies}copies")

    def Return_book(self):
        print(
            f"The book i want to retrun is {self.title} by {self.author} and i have {self.copies}  copies")


Book1 = Book("The Art Of Laziness", "Library Mindset", 3)

Book1.Borrow_book()
Book1.Return_book()
