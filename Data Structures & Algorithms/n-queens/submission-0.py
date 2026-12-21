class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        def canAttack(left_diag,right_diag, col):
            if col in cols or left_diag in left_diagonals or right_diag in right_diagonals:
                return True
            return False
            
        result = []
        rows = set()
        cols = set()
        left_diagonals = set()
        right_diagonals = set()
        def dfs(board, row, col):
            if row == n:
                result.append(board.copy())
                return

            for col in range(n):
                diag1 = col-row
                diag2 = col+row
                if not canAttack(diag1, diag2, col):
                    rows.add(row)
                    cols.add(col)
                    left_diagonals.add(diag1)
                    right_diagonals.add(diag2)
                    board_row = "."*col + 'Q' + '.' * (n-col-1)
                    board.append(board_row)
                    dfs(board,row+1,0)
                    board.pop()
                    rows.remove(row)
                    cols.remove(col)
                    left_diagonals.remove(diag1)
                    right_diagonals.remove(diag2)

        dfs([],0,0)
        return result
