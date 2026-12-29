class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        rows = [[1]]
        while len(rows) < numRows:
            prev = rows[-1]
            row = [1]
            for i in range(len(prev) - 1):
                row.append(prev[i] + prev[i + 1])
            row.append(1)
            rows.append(row)
        return rows
