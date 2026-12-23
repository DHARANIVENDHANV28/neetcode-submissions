class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        HashMap = {}
        wLen = sum(wall[0])
        overlap = 0
        for w in wall:
            sumlen = 0
            for wi in w:
                sumlen+=wi
                if sumlen == wLen:
                    continue
                if sumlen not in HashMap:
                    HashMap[sumlen] = 0
                HashMap[sumlen] += 1
                overlap = max(HashMap[sumlen],overlap)
        # print(HashMap,overlap)
        return len(wall)-overlap if HashMap else len(wall)

        