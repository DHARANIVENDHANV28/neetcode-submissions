class Solution:
    def candyCrush(self, board: List[List[int]]) -> List[List[int]]:
        ROWS,COLS = len(board),len(board[0])
        def crushfound(hs): #t/f
            found = False
            # rowwise check
            for row in range(ROWS):
                left = 0
                while left < COLS:
                    if board[row][left] == 0:
                        left += 1
                        continue

                    right = left
                    while right < COLS and board[row][left] == board[row][right]:
                        right += 1

                    if right-left >= 3:
                        found = True
                        for col in range(left, right):
                            hs.add((row, col))

                    left = right

            # colwise check
            for col in range(COLS):
                up = 0
                while up < ROWS:
                    if board[up][col] == 0:
                        up += 1
                        continue

                    down = up
                    while down < ROWS and board[up][col] == board[down][col]:
                        down += 1

                    if down-up >= 3:
                        found = True
                        for row in range(up, down):
                            hs.add((row, col))

                    up = down
            return found 

        def executecrush(hs): #zeros
            for row,col in hs:
                board[row][col] = 0
            return None

        def shift():
            for col in range(COLS):
                write = ROWS - 1

                for row in range(ROWS-1, -1, -1):
                    if board[row][col] == 0:
                        continue

                    board[write][col] = board[row][col]
                    write -= 1

                while write >= 0:
                    board[write][col] = 0
                    write -= 1

        while True:
            crushset = set()
            crush = crushfound(crushset)
            # print(crushset)
            if not crush:
                break
            executecrush(crushset)
            shift()
            # crush=False
        
        return board

