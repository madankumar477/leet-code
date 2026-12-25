class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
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
                # same number at the same level gives a duplicate combo
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                path.append(candidates[i])
                go(i + 1, left - candidates[i])
                path.pop()

        go(0, target)
        return res
