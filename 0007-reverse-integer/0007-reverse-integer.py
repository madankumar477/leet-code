class Solution:
    def reverse(self, x: int) -> int:
        limit = 2147483647
        if x == -2147483648:
            return 0   # abs() of this wont fit in 32 bits
        sign = -1 if x < 0 else 1
        x = abs(x)
        rev = 0
        while x:
            digit = x % 10
            # check before multiplying so it never overflows
            if rev > (limit - digit) // 10:
                return 0
            rev = rev * 10 + digit
            x //= 10
        return sign * rev
