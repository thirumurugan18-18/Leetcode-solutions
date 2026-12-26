class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        t=""
        for i in s[::-1]:
            if i.isalpha():
                t+=i
        l=0
        s1=""
        for  j in s:
            if j.isalpha():
                s1+=t[l]
                l+=1
            else:
                s1+=j
        return s1