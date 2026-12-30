class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        res = ''
        while columnNumber:
            columnNumber -= 1   # there is no zero, A is 1
            res = chr(ord('A') + columnNumber % 26) + res
            columnNumber //= 26
        return res
