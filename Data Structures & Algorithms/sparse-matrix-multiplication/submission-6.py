class Solution:
    def multiply(self, mat1: List[List[int]], mat2: List[List[int]]) -> List[List[int]]:
        m,k,n = len(mat1),len(mat1[0]),len(mat2[0])
        res = [[0]*n for _ in range(m)]

        for r in range(m):
            vec1 = mat1[r]
            for i in range(k):
                if mat1[r][i]==0:
                    continue
                for c in range(n):
                    res[r][c] += mat1[r][i]*mat2[i][c]
        return res
        