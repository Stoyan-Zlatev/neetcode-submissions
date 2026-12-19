class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        directions = ((0,1), (0,-1),(1,0),(-1,0))
        m, n = len(grid), len(grid[0])

        q = deque()
        visited = set()
        for row in range(m):
            for col in range(n):
                if grid[row][col] == 0:
                    q.append((row,col))
                    visited.add((row,col))


        level = 0
        while q:
            level_size = len(q)
            for _ in range(level_size):
                r, c = q.popleft()
                grid[r][c] = level
                for dr, dc in directions:
                    cr, cc = r + dr, c + dc
                    if (cr,cc) in visited or cr < 0 or cr >= m or cc >= n or cc < 0 or grid[cr][cc] != INF:
                        continue
                    q.append((cr,cc))
                    visited.add((cr,cc))
            level += 1

        