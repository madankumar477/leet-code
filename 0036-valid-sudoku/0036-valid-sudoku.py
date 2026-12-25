class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        for i in range(9):
            for j in range(9):
                ch = board[i][j]
                if ch == '.':
                    continue
                b = (i // 3) * 3 + j // 3   # which 3x3 box
                if ch in rows[i] or ch in cols[j] or ch in boxes[b]:
                    return False
                rows[i].add(ch)
                cols[j].add(ch)
                boxes[b].add(ch)
        return True
