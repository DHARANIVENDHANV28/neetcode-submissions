class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        n = len(intervals)
        remove = 0
        HashSet = set()
        for i in range(0,n):
            l1,r1 = intervals[i][0],intervals[i][1]-1
            for j in range(0,n):
                if i==j:
                    continue
                l2,r2 = intervals[j][0],intervals[j][1]-1
                # print((l1,r1),(l2,r2))
                if l1<=l2 and r1>=r2 and (l2,r2+1) not in HashSet:
                    remove += 1
                    HashSet.add((l2,r2+1))

        return n-remove
