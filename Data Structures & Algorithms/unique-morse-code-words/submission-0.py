class Solution:
    def uniqueMorseRepresentations(self,words:List[str]) -> int:
        morse={
            'a':'.-','b':'-...','c':'-.-.','d':'-..',
            'e':'.','f':'..-.','g':'--.','h':'....',
            'i':'..','j':'.---','k':'-.-','l':'.-..',
            'm':'--','n':'-.','o':'---','p':'.--.',
            'q':'--.-','r':'.-.','s':'...','t':'-',
            'u':'..-','v':'...-','w':'.--','x':'-..-',
            'y':'-.--','z':'--..'
        }

        st=set()
        for i in words:
            s=""
            for j in i:
                s+=morse[j]
            st.add(s)
        return len(st)