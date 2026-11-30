class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        n=len(code)
        ans=[0]*n
        for i in range(n):
            sm=0
            for j in range(1,abs(k)+1):
                sm+=code[(i+(j if k>=0 else -j))%n]
            ans[i]=sm
        return ans
