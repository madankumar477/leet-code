class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        # different numbers cancel each other, majority survives
        count = 0
        cur = None
        for num in nums:
            if count == 0:
                cur = num
            count += 1 if num == cur else -1
        return cur
