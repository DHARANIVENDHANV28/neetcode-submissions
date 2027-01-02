class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        HashMap = {}
        for i in range(len(heights)):
            HashMap[heights[i]] = names[i]

        output = []
        while HashMap:
            high = float('-inf')
            for k,v in HashMap.items():
                high = max(high,k)
            output.append(HashMap[high])
            HashMap.pop(high)

        return output
        