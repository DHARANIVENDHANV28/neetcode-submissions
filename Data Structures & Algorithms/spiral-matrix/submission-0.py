class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        ROWS,COLS = len(matrix),len(matrix[0])
        r,c = 0,0
        d = 0
        direction = [(0,1),(1,0),(0,-1),(-1,0)]
        visited = set()
        res = []
        cnt = 0
        while len(visited) != ROWS*COLS and cnt < 30:
            # print(res)
            # cnt+=1
            visited.add((r,c))
            res.append(matrix[r][c])
            dr,dc = direction[d%4]
            nr,nc = r+dr, c+dc
            if nr<0 or nr>=ROWS or nc<0 or nc>=COLS or (nr,nc) in visited:
                d += 1
                dr,dc = direction[d%4]
                r,c = r+dr,c+dc
                continue
            r,c = r+dr, c+dc
        
            # visited.add((r,c))
            # res.append(matrix[r][c])
            # dr,dc = direction[d%4]
            # r,c = r+dr,c+dc
        return res
        


        