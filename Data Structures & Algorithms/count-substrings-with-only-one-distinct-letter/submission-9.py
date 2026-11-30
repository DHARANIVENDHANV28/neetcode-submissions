class Solution:
    def countLetters(self, s: str) -> int:

        l = 0
        res = 0
        for r in range(len(s)):
            if s[l] != s[r]:
                n = r-l
                res+= n*(n+1)//2
                l = r
        n = len(s)-l
        res+=n*(n+1)//2
        return res



        # freq = {}
        # l = 0
        # unique = set()
        # for r in range(len(s)):
        #     if s[r] not in freq:
        #         freq[s[r]] = 0
        #     freq[s[r]] += 1
        #     while len(freq)>1:
        #         freq[s[l]]-=1
        #         if freq[s[l]] == 0:
        #             freq.pop(s[l])
        #         l+=1
        #     unique.add(s[l:r+1])
        
        # length = set()
        # for l in unique:
        #     if len(l) not in length:
        #         length.add(len(l))

        # res = 0
        # for offset in length:
        #     for i in range(len(s)-offset+1):
        #         if s[i:i+offset] in unique:
        #             res+=1        
        # return res
        