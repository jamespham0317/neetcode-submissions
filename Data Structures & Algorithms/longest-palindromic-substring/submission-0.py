class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        res = ''
        resLen = 0

        for i in range(len(s)):
            l = r = i
            while l in range(n) and r in range(n) and s[l] == s[r]:
                if r - l + 1 > resLen:
                    resLen = r - l + 1
                    res = s[l:r + 1]
                r += 1
                l -= 1

            l, r = i, i + 1
            while l in range(n) and r in range(n) and s[l] == s[r]:
                if r - l + 1 > resLen:
                    resLen = r - l + 1
                    res = s[l:r + 1]
                r += 1
                l -= 1

        return res
        