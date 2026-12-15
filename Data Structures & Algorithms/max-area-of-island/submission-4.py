from collections import deque
from typing import List

class Solution:
    DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))

    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0

        m, n = len(grid), len(grid[0])
        max_area = 0

        for r in range(m):
            for c in range(n):
                if grid[r][c] != 1:
                    continue

                grid[r][c] = 0
                q = deque([(r, c)])
                area = 1

                while q:
                    cr, cc = q.popleft()
                    for dr, dc in self.DIRECTIONS:
                        nr, nc = cr + dr, cc + dc
                        if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                            grid[nr][nc] = 0
                            q.append((nr, nc))
                            area += 1

                if area > max_area:
                    max_area = area

        return max_area
