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
        print(self.r,self.c)
        dr,dc = self.directions[direction]
        self.r,self.c = self.r+dr,self.c+dc
        if self.r>=self.height or self.r<0 or self.c>=self.width or self.c<0:
            return -1
        if len(self.queue)>=4 and (self.r,self.c) in self.hashset:
            return -1
        if self.idx<len(self.food) and [self.r,self.c] == self.food[self.idx]:
            self.idx+=1
            self.length += 1
            self.queue.append((self.r,self.c))
            self.hashset.add((self.r,self.c))
        while len(self.queue)>self.length:
            row,col = self.queue.popleft()
            self.hashset.remove((row,col))
        return self.idx
        


# Your SnakeGame object will be instantiated and called as such:
# obj = SnakeGame(width, height, food)
# param_1 = obj.move(direction)
