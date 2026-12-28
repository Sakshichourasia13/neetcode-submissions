class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        st=[s[0]]
        a=""
        ns="("
        for i in range(1,len(s)):
            ns+=s[i]
            if not st:
                a+=ns[1:-2]
                ns="("
                st=[s[i]]
            else:
                if s[i]=='(':
                    if st[-1]==-1:
                        st.pop()
                    st.append('(')
                else:
                    st.pop()
        a+=ns[1:-1]
        return a
