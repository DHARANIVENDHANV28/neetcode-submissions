class TicTacToe:

    def __init__(self, n: int):
        self.n = n
        self.grid = [['*']*n for _ in range(n)]

    def move(self, row: int, col: int, player: int) -> int:
        self.grid[row][col] = str(player)
        # print(self.grid)
        ROW,COL,DIA1,DIA2 = True,True,True,True
        for i in range(self.n):
            if self.grid[row][i]!=str(player):
                ROW = False
                break
        if ROW:
            return player
        for i in range(self.n):
            if self.grid[i][col]!=str(player):
                COL = False
                break
        if COL:
            return player
        for i in range(self.n):
            if self.grid[i][i] != str(player):
                DIA1 = False
                break
        if DIA1:
            return player
        for i in range(self.n):
            if self.grid[self.n-1-i][i] != str(player):
                DIA2 = False
                break
        if DIA2:
            return player
        return 0
        


# Your TicTacToe object will be instantiated and called as such:
# obj = TicTacToe(n)
# param_1 = obj.move(row,col,player)
