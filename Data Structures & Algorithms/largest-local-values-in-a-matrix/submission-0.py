class Solution:
    def largestLocal(self, grid: List[List[int]]) -> List[List[int]]:
        ROWS,COLS = len(grid)-2,len(grid[0])-2
        res = [[0]*ROWS for _ in range(ROWS)]
        directions = [[1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,1],[-1,-1],[1,-1]]
        for r in range(ROWS):
            for c in range(COLS):
                r1,c1 = r+1,c+1
                maxVal = grid[r1][c1]
                for dr,dc in directions:
                    nr,nc = r1+dr,c1+dc
                    if nr<0 or nc<0 or nr>=ROWS+2 or nc>=COLS+2:
                        continue
                    maxVal = max(maxVal,grid[nr][nc])
                res[r][c] = maxVal
        return res
                    
