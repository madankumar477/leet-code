class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res = []

        def go(pos):
            if pos == len(nums):
                res.append(nums[:])
                return
            for i in range(pos, len(nums)):
                nums[pos], nums[i] = nums[i], nums[pos]
                go(pos + 1)
                nums[pos], nums[i] = nums[i], nums[pos]   # undo

        go(0)
        return res
