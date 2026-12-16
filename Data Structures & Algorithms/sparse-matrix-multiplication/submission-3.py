class Solution:
    def multiply(self, mat1: List[List[int]], mat2: List[List[int]]) -> List[List[int]]:
        m,k,n = len(mat1),len(mat1[0]),len(mat2[0])
        res = [[0]*n for _ in range(m)]

        for r in range(m):
            vec1 = mat1[r]
            for c in range(n):
                vec2 = [mat2[i][c] for i in range(k)]
                dot = 0
                for i in range(k):
                    dot += vec1[i]*vec2[i]
                # print(vec1,vec2,dot)
                res[r][c] = dot
        # print(res)
        return res
        