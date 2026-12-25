class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []

        def build(cur, opened, closed):
            if len(cur) == 2 * n:
                res.append(cur)
                return
            if opened < n:
                build(cur + '(', opened + 1, closed)
            # can only close something that is already open
            if closed < opened:
                build(cur + ')', opened, closed + 1)

        build('', 0, 0)
        return res
