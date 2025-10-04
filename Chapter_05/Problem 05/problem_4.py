dic = {}

name = input("Enter your name: ")
lang = input("Enter your favourite language: ")
dic.update({name : lang})
name2 = input("Enter your name: ")
lang2 = input("Enter your favourite language: ")
dic.update({name2 : lang2})
name3 = input("Enter your name: ")
lang3 = input("Enter your favourite language: ")
dic.update({name3 : lang3})
# if the same name repeats the key updates
# if the value is same it doesnt make a change
name4 = input("Enter your name: ")
lang4 = input("Enter your favourite language: ")
dic.update({name4 : lang4})
print(dic)