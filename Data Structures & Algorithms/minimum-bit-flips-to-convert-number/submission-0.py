class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        s=format(start,'032b')
        g=format(goal,'032b')
        c=0
        for i in range(32):
            if s[i]!=g[i]:
                c+=1
        return c

