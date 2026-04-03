import Sudoku

matrix=Sudoku.Sudoku([
    [5, 0, 0, 0, 9, 0, 0, 7, 0],
    [0, 6, 0, 3, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 8, 0, 0, 3, 0, 6],
    [7, 0, 0, 0, 0, 0, 8, 0, 0],
    [9, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 8, 0, 6, 0, 0, 1, 0, 0],
    [0, 0, 0, 0, 7, 0, 0, 2, 0],
    [0, 0, 0, 0, 5, 0, 0, 0, 0]
])
changes=1
n=0
while n<10:
    for i in range(0,9):
        print(matrix.matrix[i])
    for i in range(0,9):
        print(matrix.notes[i])
    changes=0
    print("linie noua")
    for num in range(1,10):
        for i in range(0,3):
            for j in range(0,3):
                pos=matrix.possiblePositions(num,i,j)
                if len(pos)==1:
                    matrix.addNumber(num,i,j,pos)
                    changes+=1
    print(changes)
    if changes==0:
        n+=1
    else: n=0