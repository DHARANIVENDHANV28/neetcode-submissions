class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        # print(int(c**0.5))
        array = [i**2 for i in range(0,int(c**0.5)+1)]
        l,r = 0,len(array)-1

        while l<=r:
            val = array[l]+array[r]
            if val == c:
                return True
            elif val>c:
                r-=1
            else:
                l+=1
        return False
            
