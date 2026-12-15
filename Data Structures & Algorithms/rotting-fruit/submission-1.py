class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = ((1,0),(-1, 0), (0,1), (0,-1))
        m, n = len(grid), len(grid[0])
        fresh_fruits = 0
        q = deque()
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    fresh_fruits += 1
                elif grid[r][c] == 2:
                    q.append((r,c))
        if fresh_fruits == 0:
            return 0

        seconds = 0
        while q:
            level_size = len(q)
            seconds += 1
            for _ in range(level_size):
                cx, cy = q.popleft()
                for dx, dy in directions:
                    nx, ny = dx + cx, dy + cy
                    if 0<=nx<m and 0<=ny<n and grid[nx][ny] == 1:
                        q.append((nx,ny))
                        grid[nx][ny] = 2
                        fresh_fruits -= 1
            if fresh_fruits == 0:
                return seconds

        return -1