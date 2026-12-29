class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        low = prices[0]   # cheapest day so far
        best = 0
        for p in prices:
            low = min(low, p)
            best = max(best, p - low)
        return best
