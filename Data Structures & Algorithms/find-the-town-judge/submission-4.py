class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        has=[0]*(n+1)
       
        for i in trust:
            has[i[1]]+=1
            has[i[0]]-=1
        for i in range(1,len(has)):
            if has[i]==n-1:
                return i

        return -1