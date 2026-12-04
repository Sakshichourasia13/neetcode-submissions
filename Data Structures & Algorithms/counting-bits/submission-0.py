class Solution:
    def countBits(self, n: int) -> List[int]:
        sm=[0]
        for i in range(1,n+1):
            sm.append(bin(i)[2:].count('1'))
        return sm