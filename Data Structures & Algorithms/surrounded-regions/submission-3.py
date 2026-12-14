class Solution:
    def solve(self, board: List[List[str]]) -> None:
        directions = ((1,0),(-1,0),(0,1),(0,-1))
        rows, cols = len(board), len(board[0])
        visited = set()
        def dfs(r,c):
            if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] != 'O':
                return

            visited.add((r,c))
            board[r][c] = '#'
            for dr, dc in directions:
                if not (r+dr,c+dc) in visited:
                    dfs(r+dr,c+dc)

        q = deque()
        for row in range(rows):
            if board[row][0] == 'O':
                q.append((row,0))
            if board[row][cols-1] == 'O':
                q.append((row,cols-1))
        
        for col in range(cols):
            if board[0][col] == 'O':
                q.append((0, col))
            if board[-1][col] == 'O':
                q.append((rows-1, col))

        while q:
            cr, cc = q.popleft()
            if not board[cr][cc] == '#':
                dfs(cr,cc)

        for row in range(rows):
            for col in range(cols):
                if board[row][col] == 'O':
                    board[row][col] = 'X'
                elif board[row][col] == '#':
                    board[row][col] = 'O'