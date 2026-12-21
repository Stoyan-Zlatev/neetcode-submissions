class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        result = []
        cols = set()
        left_diagonals = set()
        right_diagonals = set()
        def dfs(board, row):
            if row == n:
                result.append(board.copy())
                return

            for col in range(n):
                diag1 = col-row
                diag2 = col+row
                if not (col in cols or diag1 in left_diagonals or diag2 in right_diagonals):
                    cols.add(col)
                    left_diagonals.add(diag1)
                    right_diagonals.add(diag2)
                    board_row = "."*col + 'Q' + '.' * (n-col-1)
                    board.append(board_row)
                    dfs(board,row+1)
                    board.pop()
                    cols.remove(col)
                    left_diagonals.remove(diag1)
                    right_diagonals.remove(diag2)

        dfs([],0)
        return result
