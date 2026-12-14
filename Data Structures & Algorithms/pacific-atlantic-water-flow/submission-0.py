class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        directions = ((1,0),(-1,0),(0,1),(0,-1))
        rows, cols = len(heights), len(heights[0])
        pacific, atlantic = set(), set()

        def dfs(r, c, visited, parent):
            if (r,c) in visited or r < 0 or c < 0 or r == rows or c == cols or heights[r][c] < parent:
                return

            visited.add((r,c))
            for dr, dc in directions:
                dfs(r+dr,c+dc, visited, heights[r][c])
            
        for col in range(cols):
            dfs(0, col, pacific, heights[0][col])
            dfs(rows-1, col, atlantic, heights[rows-1][col])

        for row in range(rows):
            dfs(row, 0, pacific, heights[row][0])
            dfs(row, cols-1, atlantic, heights[row][cols-1])

        res = []
        for row in range(rows):
            for col in range(cols):
                if (row,col) in pacific and (row,col) in atlantic:
                    res.append([row, col])

        return res

