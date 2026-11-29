class Solution:
    def minOperations(self, s: str) -> int:
        a,b=0,0
        t=0
        u=1
        for i in range(len(s)):
            if s[i]!=str(t):
                a+=1
            t=int(not(t))
            if s[i]!=str(u):
                b+=1
            u=int(not(u))
        return min(a,b)