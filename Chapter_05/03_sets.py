# # for an empty set use this
s = set()
print(s)


s = {5,5,5,4,5,1231,424,1231,4}
print(s,type(s))


# SET METHODS
s1 = {23 ,54  ,2,4,1,0}
s2 = {23, 45,3,4,2,1}
s1.add(35)
s1.remove(23)
print(s1.__len__())
s1.pop()

print(s1.union(s2))
print(s1.intersection(s2))
print(s2.intersection(s1))

