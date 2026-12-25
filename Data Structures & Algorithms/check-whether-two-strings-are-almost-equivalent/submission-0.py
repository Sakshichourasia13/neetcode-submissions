class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        h1=Counter(word1)
        h2=Counter(word2)

        for i in h1:
            if i not in h2: h2[i]=0
            if abs(h2[i]-h1[i])>3:
                return False
        for i in h2:
            if i not in h1: h1[i]=0
            if abs(h2[i]-h1[i])>3:
                return False
        return True
        
