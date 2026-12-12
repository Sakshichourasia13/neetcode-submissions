class Solution:
    def totalMoney(self, n: int) -> int:
        sm=0
        r=n%7
        n=n//7
        for i in range(n):
            sm+=(7*(2*(i+1)+6))//2
        
        sm+=(r*(2*(n+1)+r-1))//2
        return sm

