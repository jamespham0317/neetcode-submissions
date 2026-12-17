class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        res = 0

        def countPali(l, r):
            res = 0
            while l in range(n) and r in range(n) and s[l] == s[r]:
                res += 1
                l -= 1
                r += 1
            return res

        for i in range(n):
            res += countPali(i, i)
            res += countPali(i, i + 1)

        return res