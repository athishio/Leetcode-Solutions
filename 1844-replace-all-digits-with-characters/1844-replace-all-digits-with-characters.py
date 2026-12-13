class Solution:
    def replaceDigits(self, s: str) -> str:
        chars=list(s)
        for i in range(1,len(s),2):
            prev=ord(chars[i-1])
            shift=int(chars[i])
            chars[i]=chr(prev+shift)
        return "".join(chars)