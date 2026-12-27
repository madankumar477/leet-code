class Solution:
    def climbStairs(self, n: int) -> int:
        # ways to reach a step = ways from the last two steps
        a, b = 1, 1
        for _ in range(n - 1):
            a, b = b, a + b
        return b
