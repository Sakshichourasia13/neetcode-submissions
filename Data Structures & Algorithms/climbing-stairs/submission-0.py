from math import sqrt
class Solution:
    def climbStairs(self, n: int) -> int:
        s5=sqrt(5)
        phi=(1+s5)/2
        psi=(1-s5)/2
        return int((phi**(n+1)-psi**(n+1))/s5)