matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
trans = [
    [0,0,0],
    [0,0,0],
    [0,0,0]
]
for row in range(len(matrix)):
    for column in range(len(matrix)):
        trans[column][row] = matrix[row][column]
print(trans)
for i in trans:
    print(i)