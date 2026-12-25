class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        res = []
        path = []

        def go(start, left):
            if left == 0:
                res.append(path[:])
                return
            for i in range(start, len(candidates)):
                if candidates[i] > left:
                    break
                path.append(candidates[i])
                go(i, left - candidates[i])   # i again, same number can be reused
                path.pop()

        go(0, target)
        return res
