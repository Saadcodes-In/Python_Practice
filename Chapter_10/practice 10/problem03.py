class anything:
     a = 3

s  = anything()
print(s.a)
s.a = 0
print(s.a)
print(anything.a)
# The class attribute doesn't change