class Solution:
    def repeatedCharacter(self, s: str) -> str:
        has={}
        for i in s:
            has[i]=has.get(i,0)+1

            if has[i]==2:
                return i 
