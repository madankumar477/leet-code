class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        if dividend == -2147483648 and divisor == -1:
            return 2147483647
        negative = (dividend < 0) != (divisor < 0)
        # keep both negative, since -2^31 has no positive version in 32 bits
        if dividend > 0:
            dividend = -dividend
        if divisor > 0:
            divisor = -divisor
        res = 0
        while dividend <= divisor:
            chunk = divisor
            count = -1
            # keep doubling the chunk while it still fits
            while chunk >= -1073741824 and dividend <= chunk + chunk:
                chunk += chunk
                count += count
            dividend -= chunk
            res += count
        return res if negative else -res
