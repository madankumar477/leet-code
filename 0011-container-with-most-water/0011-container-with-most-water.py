class Solution:
    def maxArea(self, height: list[int]) -> int:
        l, r = 0, len(height) - 1
        best = 0
        while l < r:
            best = max(best, (r - l) * min(height[l], height[r]))
            # the shorter wall is the limit, so move that one
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return best
