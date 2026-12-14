class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions = ((1,0), (-1,0), (0,1), (0,-1))
        islands_count = 0
        rows, cols = len(grid), len(grid[0])

        def bfs(r, c):
            q = deque([(r,c)])
            while q:
                curr_row, curr_col = q.popleft()
                for dr, dc in directions:
                    nr, nc = curr_row + dr, curr_col + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                        grid[nr][nc] = "0"
                        q.append((nr,nc))  

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == "1":
                    islands_count += 1
                    bfs(row,col)
                     

        return islands_count