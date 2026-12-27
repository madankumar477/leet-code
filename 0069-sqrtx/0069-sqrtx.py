class Solution:
    def mySqrt(self, x: int) -> int:
        lo, hi = 1, x
        ans = 0
        while lo <= hi:
            mid = (lo + hi) // 2
            if mid <= x // mid:
                ans = mid
                lo = mid + 1
            else:
                hi = mid - 1
        return ans
