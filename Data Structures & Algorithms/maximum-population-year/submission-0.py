class Solution:
    def maximumPopulation(self, logs: List[List[int]]) -> int:
        has=[0]*101
        for b,d in logs:
            has[b-1950]+=1
            has[d-1950]-=1
        a=p=f=0
        for i,j in enumerate(has):
            a+=j
            if a>p:
                p=a
                f=1950+i
        return f
