class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        directions = ((1,0), (-1,0), (0,1), (0,-1))
        m, n = len(grid), len(grid[0])
        max_area = 0
        for r in range(m):
            for c in range(n):
                area = 0
                if grid[r][c] == 1:
                    q = deque([(r,c)])
                    grid[r][c] = '#'
                    while q:
                        level_size = len(q)
                        area += level_size
                        for _ in range(level_size):
                            cr, cc = q.popleft()
                            for dr, dc in directions:
                                nr, nc = cr + dr, cc + dc
                                if nr < 0 or nc < 0 or nr >= m or nc >= n or grid[nr][nc] != 1:
                                    continue
                                grid[nr][nc] = '#'
                                q.append((nr,nc))
                max_area = max(max_area, area)

        return max_area