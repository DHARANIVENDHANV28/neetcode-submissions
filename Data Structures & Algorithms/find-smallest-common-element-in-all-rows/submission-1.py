class Solution:
    def smallestCommonElement(self, mat: List[List[int]]) -> int:
        HashMap = {} #number:RowLoc
        ROWS,COLS = len(mat),len(mat[0])

        for c in range(COLS):
            for r in range(ROWS):
                val = mat[r][c]
                if val not in HashMap:
                    HashMap[val] = 0
                HashMap[val] += 1
                if HashMap[val] == ROWS:
                    return val
        return -1
        