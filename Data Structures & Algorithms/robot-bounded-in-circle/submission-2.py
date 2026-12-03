class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        x,y,d = 0,0,0
        cnt = 100000
        visited = set()
        visited.add((0,0,0))
        while cnt>0:
            for i,cmd in enumerate(instructions):
                if cmd == 'G':
                    x += directions[d][0]
                    y += directions[d][1]
                elif cmd == 'R':
                    d = (d+1)%4
                elif cmd == 'L':
                    d = (d+3)%4
                if i == len(instructions)-1 and (x,y,d) == (0,0,0):
                    return True
                
            cnt-=1
        
        return False
                    
