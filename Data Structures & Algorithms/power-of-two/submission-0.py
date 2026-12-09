class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        i=1
        while n>=i:
            if n==i:
                return True
            i*=2
        return False