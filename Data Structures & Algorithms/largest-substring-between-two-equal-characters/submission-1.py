class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        mx=-1
        has=Counter(s)
        for i in range(len(s)):
            if has[s[i]]>1:
                j=len(s)-1
                while j>i and s[j]!=s[i]:
                    j-=1
                mx=max(mx,j-i-1)
        return mx