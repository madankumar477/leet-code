class Solution:
    def countAndSay(self, n: int) -> str:
        s = '1'
        for _ in range(n - 1):
            new = ''
            i = 0
            while i < len(s):
                # j goes to the end of the same digit run
                j = i
                while j < len(s) and s[j] == s[i]:
                    j += 1
                new += str(j - i) + s[i]
                i = j
            s = new
        return s
