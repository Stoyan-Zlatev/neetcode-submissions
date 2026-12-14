class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands_count = 0
        rows, cols = len(grid), len(grid[0])
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == "1":
                    print(row,col)
                    islands_count += 1
                    q = deque([(row,col)])
                    while q:
                        curr_row, curr_col = q.popleft()
                        if curr_row > 0 and grid[curr_row-1][curr_col] == "1":
                            grid[curr_row-1][curr_col] = "0"
                            q.append((curr_row-1,curr_col))
                        if curr_row < rows - 1 and grid[curr_row+1][curr_col] == "1":
                            grid[curr_row+1][curr_col] = "0"
                            q.append((curr_row+1,curr_col))
                        if curr_col > 0 and grid[curr_row][curr_col-1] == "1":
                            grid[curr_row][curr_col-1] = "0"
                            q.append((curr_row,curr_col-1))
                        if curr_col < cols - 1 and grid[curr_row][curr_col+1] == "1":
                            grid[curr_row][curr_col+1] = "0"
                            q.append((curr_row,curr_col+1))

        return islands_count