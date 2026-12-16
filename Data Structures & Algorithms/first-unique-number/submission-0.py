class FirstUnique:

    def __init__(self, nums: List[int]):
        self.HashMap = {}
        self.array = []
        for n in nums:
            self.array.append(n)
            if n not in self.HashMap:
                self.HashMap[n] = 0
            self.HashMap[n] += 1
    def showFirstUnique(self) -> int:
        for n in self.array:
            if self.HashMap[n]==1:
                return n
        return -1
    def add(self, value: int) -> None:
            self.array.append(value)
            if value not in self.HashMap:
                self.HashMap[value] = 0
            self.HashMap[value] += 1


# Your FirstUnique object will be instantiated and called as such:
# obj = FirstUnique(nums)
# param_1 = obj.showFirstUnique()
# obj.add(value)
