# * * *
# * * for n = 3
# * * *

# n = int(input("Enter the number:"))
# for i in range(3,n+1):
#     print('*' * i)
#     print("*" * (i-2), "*" * (i-2))

#     print('*' * i)


n = int(input("Enter the number:"))
for i in range(1,n+1):
    if(i==1 or i==n):
        print('*' * n)
    else:
        print('*')
        print(' '* (n-2))
        print('*')