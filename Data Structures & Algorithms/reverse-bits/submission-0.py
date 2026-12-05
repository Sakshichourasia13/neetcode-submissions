class Solution:
    def reverseBits(self, n: int) -> int:
        n=bin(n)[2:].zfill(32)[::-1]
        ans=0
        for i in range(32):
            if n[i]=='1':
                ans+=2**(31-i)
        return ans