class Solution:
    def timeRequiredToBuy(self, t: List[int], k: int) -> int:
        c=0
        i=0
        n=len(t)
        while t[k]!=0:
            if t[i]==0:
                i=(i+1)%n
                continue
            t[i]-=1
            c+=1
            i=(i+1)%n
       
        return c
