class Solution:
    def robotSim(self, commands: List[int], obstacles: List[List[int]]) -> int:
        obs = set()
        for o in obstacles:
            obs.add(tuple(o))
        dir_1 = {'N':'E','E':'S','S':'W','W':'N'}
        dir_2 = {'N':'W','W':'S','S':'E','E':'N'} 
        # directions = {'N':(0,1),'S':(0,-1),'E':(1,0),'W':(-1,0)}
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        x,y,d = 0,0,0
        res = 0
        for cmd in commands:
            if cmd==-1:
                d = (d+1)%4
            elif cmd==-2:
                d = (d+3)%4
            else:
                dx,dy = directions[d]
                for _ in range(cmd):
                    if (x+dx,y+dy) in obs:
                        break
                    x+=dx
                    y+=dy
                    res = max(res,x*x+y*y)
        return res 
