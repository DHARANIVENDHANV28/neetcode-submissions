class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        res = 0
        n = len(nums)
        # sub = []
        for i in range(n):
            tmp = []
            for j in range(i,n):
                tmp.append(nums[j])
                # print(tmp)
                res += (len(set(tmp)))**2
        #         sub.append(tmp.copy())
        # print(sub)


                
        return res
