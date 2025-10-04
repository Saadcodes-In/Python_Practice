

names = ["Ali", "John", "Zara", "Michael", "Sara", "Bob"]
# always remeber the syntax 
my_lambda = sorted(names, key=lambda name :  len(name))

print(my_lambda)
