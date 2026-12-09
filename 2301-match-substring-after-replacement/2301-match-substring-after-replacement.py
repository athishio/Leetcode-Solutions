class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed={}
        for old, new in mappings:
            if old not in allowed:
                allowed[old]=set()
            allowed[old].add(new)
        m=len(sub)
        n=len(s)
        for i in range(n-m+1):
            valid=True
            for j in range(m):
                sub_char=sub[j]
                text_char=s[i+j]
                if (sub_char!=text_char and text_char not in allowed.get(sub_char,set())):
                    valid=False
                    break
            if valid:
                return True
        return False