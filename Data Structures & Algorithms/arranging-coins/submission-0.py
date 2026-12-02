class Solution:
    def arrangeCoins(self, n: int) -> int:
        i=1
        sm=0
        while sm<n:
            sm+=2+(i-1)
            i+=1
            
        return i-1