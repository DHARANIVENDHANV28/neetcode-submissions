class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        r,c,d,val = 0,0,0,1
        res = [[0]*n for _ in range(n)]
        # print(res)
        seen = set()

        while val<=n*n:
            res[r][c] = val
            seen.add((r,c))
            # print(r,c,val)
            dr,dc = directions[d%4]
            nr,nc = r+dr,c+dc
            
            if nr<0 or nc<0 or nr>=n or nc>=n or (nr,nc) in seen:
                d+=1
                dr,dc = directions[d%4]
            r,c = r+dr,c+dc
            val+=1

        return res


# class Solution:
#     def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
#         ROWS,COLS = len(matrix),len(matrix[0])
#         r,c,d = 0,0,0
#         direction = [(0,1),(1,0),(0,-1),(-1,0)]
#         visited = set()
#         res = []
#         while len(visited) != ROWS*COLS:
#             visited.add((r,c))
#             res.append(matrix[r][c])
#             dr,dc = direction[d%4]
#             nr,nc = r+dr, c+dc
#             if nr<0 or nr>=ROWS or nc<0 or nc>=COLS or (nr,nc) in visited:
#                 d += 1
#                 dr,dc = direction[d%4]
#             r,c = r+dr,c+dc
#         return res

        