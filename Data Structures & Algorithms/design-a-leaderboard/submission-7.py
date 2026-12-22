class Leaderboard:

    def __init__(self):
        self.leaderboard = {}
        
    def addScore(self, playerId: int, score: int) -> None:
        if playerId not in self.leaderboard:
            self.leaderboard[playerId] = 0
        self.leaderboard[playerId]+=score

    def top(self, K: int) -> int:
        heap = []
        heapq.heapify(heap)

        for k,v in self.leaderboard.items():
            heapq.heappush(heap,v)
            if len(heap)>K:
                heapq.heappop(heap)
        return sum(heap)


    def reset(self, playerId: int) -> None:
        self.leaderboard[playerId] = 0
        


# Your Leaderboard object will be instantiated and called as such:
# obj = Leaderboard()
# obj.addScore(playerId,score)
# param_2 = obj.top(K)
# obj.reset(playerId)
