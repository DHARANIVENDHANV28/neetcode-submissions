class SnakeGame:

    def __init__(self, width: int, height: int, food: List[List[int]]):
        self.directions = {"R":(0,1),"L":(0,-1),"U":(-1,0),"D":(1,0)}
        self.idx = 0
        self.r,self.c = 0,0
        self.height = height
        self.width = width
        self.food = food
        self.queue = deque()
        self.queue.append((0,0))
        self.length = 1
        self.hashset = set()
        self.hashset.add((0,0))
    def move(self, direction: str) -> int:
        dr,dc = self.directions[direction]
        nr,nc = self.r+dr,self.c+dc
        if nr>=self.height or nr<0 or nc>=self.width or nc<0:
            return -1
        eating = (self.idx<len(self.food) and self.food[self.idx] == [nr,nc])

        if not eating:
            tail = self.queue.popleft()
            self.hashset.remove(tail)
        
        if (nr,nc) in self.hashset:
            return -1
        
        self.r,self.c = nr,nc
        self.queue.append((nr,nc))
        self.hashset.add((nr,nc))
        
        if eating:
            self.idx += 1 
        return self.idx
        


# Your SnakeGame object will be instantiated and called as such:
# obj = SnakeGame(width, height, food)
# param_1 = obj.move(direction)
