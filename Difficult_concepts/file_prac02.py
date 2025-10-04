names = []
with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())
for name in sorted(names):
    if name == "david":

        print(f"Hello, {name}")
    else: 
        break   