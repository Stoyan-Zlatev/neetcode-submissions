class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        row_templates = ["." * c + "Q" + "." * (n - c - 1) for c in range(n)]
        result = []
        cols = set()
        left_diagonals = set()
        right_diagonals = set()
        def dfs(row, queens):
            if row == n:
                result.append([row_templates[c] for c in queens])
                return

            for col in range(n):
                diag1 = col-row
                diag2 = col+row
                if not (col in cols or diag1 in left_diagonals or diag2 in right_diagonals):
                    cols.add(col)
                    left_diagonals.add(diag1)
                    right_diagonals.add(diag2)
                    queens.append(col)
                    dfs(row+1,queens)
                    queens.pop()
                    cols.remove(col)
                    left_diagonals.remove(diag1)
                    right_diagonals.remove(diag2)

        dfs(0, [])
        return result
