class Solution:
    def myPow(self, x: float, n: int) -> float:
        p = abs(n)
        res = 1.0
        while p:
            if p % 2 == 1:
                res *= x
            x *= x   # square the base, halve the power
            p //= 2
        # flip at the end, doing 1/x first loses precision
        return 1 / res if n < 0 else res
