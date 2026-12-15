class Solution:
    def luckyNumbers(self, mat: List[List[int]]) -> List[int]:
        ans=[]
        c=[[mat[i][j] for i in range(len(mat))]for j in range(len(mat[0]))]
        for i in range(len(mat)):
            mn=min(mat[i])

            for j in range(len(mat[0])):
                if mn==mat[i][j] and mat[i][j]==max(mat[k][j] for k in range(len(mat))):
                    ans.append(mat[i][j])

        return ans
