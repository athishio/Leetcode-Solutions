class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        prefix = [-1] * (n + 1)
        suffix = [-1] * (n + 1)
        j = 0
        prefix[0] = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1
            if j == m:
                break
            j += 1
            prefix[i + 1] = j
        if prefix[n] != -1:
            return True
        j = m - 1
        suffix[n] = m
        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1
            if j < 0:
                break
            suffix[i] = j
            j -= 1
        for i in range(n):
            if prefix[i] != -1 and suffix[i + 1] != -1:
                if prefix[i] < suffix[i + 1]:
                    return True
        return False