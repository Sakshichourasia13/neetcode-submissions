class Solution:
    def convertToTitle(self, cn: int) -> str:
        ans=""
        while cn>0:
            cn-=1
            ans+=chr(ord('A')+(cn%26))
            cn//=26
        return ans[::-1]
