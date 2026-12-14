class Solution:
    def solve(self, board: List[List[str]]) -> None:
        directions = ((1,0),(-1,0),(0,1),(0,-1))
        rows, cols = len(board), len(board[0])
        visited = set()

        def bfs(r, c):
            q = deque([(r,c)])
            board[r][c] = 'X'
            visited.add((r,c))
            stack = []
            while q:
                cr, cc = q.popleft()
                stack.append((cr,cc))
                for dr, dc in directions:
                    nr, nc = cr + dr, cc + dc
                    if nr < 0 or nc < 0 or nc >= cols or nr >= rows:
                        continue
                    elif (nr == 0 or nc == 0 or nc == cols -1 or nr == rows - 1) and board[nr][nc] == 'O':
                        while stack:
                            sr, sc = stack.pop()
                            board[sr][sc] = 'O'
                        while q:
                            sr, sc = q.popleft()
                            board[sr][sc] = 'O'
                        break
                    elif board[nr][nc] == 'O':
                        visited.add((nr, nc))
                        q.append((nr,nc))
                        board[nr][nc] = 'X'

        for row in range(1,rows-1):
            for col in range(1, cols-1):
                if not (row,col) in visited and board[row][col] == 'O':
                    bfs(row,col)

        