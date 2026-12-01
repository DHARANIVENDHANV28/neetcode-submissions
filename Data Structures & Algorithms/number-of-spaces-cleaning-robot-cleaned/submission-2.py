class Solution:
    def numberOfCleanRooms(self, room: List[List[int]]) -> int:

        directions = [(0,1),(1,0),(0,-1),(-1,0)] #r,d,l,u
        visited,cleaned = set(),set()
        ROWS,COLS = len(room),len(room[0])

        r,c,d = 0,0,0

        while (r,c,d) not in visited:
            visited.add((r,c,d))
            cleaned.add((r,c))
            dr,dc = directions[d]
            nr,nc = r+dr,c+dc
            #No directional changes required
            if 0<=nr<ROWS and 0<=nc<COLS and room[nr][nc]==0:
                r,c = nr,nc
            #directional changes required
            else:
                d = (d+1)%4
        
        return len(cleaned)

