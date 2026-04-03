class Sudoku:
    def __init__(self,matrix):
            self.matrix=matrix
            self.notes=[[[0] for _ in range(9)] for _ in range(9)]

    
    def isNumberIn(self,num,x,y):
        x=x*3
        y=y*3
        testArray = [row[y:y+3] for row in self.matrix[x:x+3]]
        return any(num in row for row in testArray)

    def possiblePositions(self,num,x,y):
        posiblePosition=[]
        if self.isNumberIn(num,x,y):
            posiblePosition=[]
        else:
            x=x*3
            y=y*3
            testArray = [row[y:y+3] for row in self.matrix[x:x+3]]
            for i in range(0,3):
                for j in range(0,3):
                    if testArray[i][j]==0:
                        if num not in self.matrix[x+i] and self.numOfNotes(x+i,y+j,num,"x")<2:
                            if num not in [self.matrix[r][j+y] for r in range(9)] and self.numOfNotes(x+i,y+j,num,"y")<2:
                                posiblePosition.append([i,j])
        if len(posiblePosition)==2:
            for i in range(0,2):
                if self.notes[x+posiblePosition[i][0]][y+posiblePosition[i][1]]==[0]:
                    self.notes[x+posiblePosition[i][0]][y+posiblePosition[i][1]]=[num]
                elif num not in self.notes[x+posiblePosition[i][0]][y+posiblePosition[i][1]]:
                    self.notes[x+posiblePosition[i][0]][y+posiblePosition[i][1]].append(num)
        self.noteCleaner()
        self.notePromotion()
        self.noteCleaner()
        return posiblePosition
    
    def addNumber(self,num,x,y,pos):
        self.matrix[3*x+pos[0][0]][3*y+pos[0][1]]=num
        
    def numOfNotes(self,x,y,num,string):
        count=0
        if string == "x":
            for i in range(9):
                if num in self.notes[x][i]:
                    count += 1
                
        elif string == "y":
            for i in range(9):
                if num in self.notes[i][y]:
                    count += 1
        return count

    def noteCleaner(self):
        for i in range(9):
            for j in range(9):
                if self.matrix[i][j]!=0:
                    self.notes[i][j]=[0]
                    x=(i//3)*3
                    y=(j//3)*3
                    for xi in range(x,x+3):
                        for ji in range(y,y+3):
                            if self.matrix[i][j] in self.notes[xi][ji]:
                                if self.notes[xi][ji]==[self.matrix[i][j]]:
                                    self.notes[xi][ji]=[0]
                                else:
                                    self.notes[xi][ji].remove(self.matrix[i][j])
                    for xi in range(9):
                        if self.matrix[i][j] in self.notes[xi][j]:
                            if self.notes[xi][j]==[self.matrix[i][j]]:
                                    self.notes[xi][j]=[0]
                            else:
                                 self.notes[xi][j].remove(self.matrix[i][j])
                    for ji in range(9):
                        if self.matrix[i][j] in self.notes[i][ji]:
                            if self.notes[i][ji]==[self.matrix[i][j]]:
                                    self.notes[i][ji]=[0]
                            else:
                                 self.notes[i][ji].remove(self.matrix[i][j])
                
            
                

 
 
    def notePromotion(self):
        for x in range(0,9,3):
            for y in range(0,9,3):
                testArray = [row[y:y+3] for row in self.notes[x:x+3]]
                for num in range(1, 10):
                    count = 0

                    for i in range(3):
                        for j in range(3):
                            if num in testArray[i][j]:
                                count += 1
                                pos = (i, j)
                    if count == 1:
                        if self.matrix[x + pos[0]][y + pos[1]] == 0:
                            self.matrix[x + pos[0]][y + pos[1]] = num
                            self.notes[x + pos[0]][y + pos[1]] = [0]
        

                    