class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        row_strings = ["." * col + "Q" + "." * (n - col - 1) for col in range(n)]
        solutions = []
        queen_cols = []  # queen_cols[row] = col index of the queen in that row

        used_cols = set()
        used_main_diags = set()  # '\' diagonals (col - row is constant)
        used_anti_diags = set()  # '/' diagonals (col + row is constant)

        def backtrack(row: int) -> None:
            if row == n:
                solutions.append([row_strings[col] for col in queen_cols])
                return

            for col in range(n):
                main_diag = col - row
                anti_diag = col + row

                if (
                    col in used_cols
                    or main_diag in used_main_diags
                    or anti_diag in used_anti_diags
                ):
                    continue

                # Place queen
                used_cols.add(col)
                used_main_diags.add(main_diag)
                used_anti_diags.add(anti_diag)
                queen_cols.append(col)

                backtrack(row + 1)

                # Undo placement
                queen_cols.pop()
                used_anti_diags.remove(anti_diag)
                used_main_diags.remove(main_diag)
                used_cols.remove(col)

        backtrack(0)
        return solutions
