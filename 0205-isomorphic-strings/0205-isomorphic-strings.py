class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        # mapping has to match in both directions
        a, b = {}, {}
        for x, y in zip(s, t):
            if a.setdefault(x, y) != y or b.setdefault(y, x) != x:
                return False
        return True
