class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_area = 0

        m = len(grid)
        n = len(grid[0])
        curr = 0
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]


        def dfs(x, y):
            nonlocal curr
            
            if grid[x][y] == 0:
                return

            grid[x][y] = 0
            curr += 1

            for dx, dy in dirs:
                nx = dx + x
                ny = dy + y

                if 0 <= nx < m and 0 <= ny < n:
                    dfs(nx, ny)

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    dfs(i, j)
                    max_area = max(max_area, curr)
                    curr = 0

        return max_area

            

            
        