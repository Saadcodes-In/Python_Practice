


matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9],
]
print(matrix)
for i in matrix:
    print(i)
print(len(matrix))
for row in range(len(matrix)):
    for column in range(len(matrix)):
        print(matrix[row][column],end=", ")
        

print(matrix[1][1])