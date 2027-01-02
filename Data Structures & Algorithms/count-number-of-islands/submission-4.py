class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        

        m = len(grid)
        n = len(grid[0])
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def dfs(x, y):
            if grid[x][y] == '0':
                return

            grid[x][y] = '0'

            for dx, dy in dirs:
                nx = dx + x
                ny = dy + y

                if 0 <= nx < m and 0 <= ny < n:
                    dfs(nx, ny)
        count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == '1':
                    dfs(i, j)
                    count += 1

        return count


