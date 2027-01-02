class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        INF = 2 ** 31 - 1
        m = len(grid)
        n = len(grid[0])

        queue = deque()

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    queue.append((i, j))

        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        while queue:
            x, y = queue.popleft()
            
            for dx, dy in dirs:
                nx = dx + x
                ny = dy + y

                if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == INF:
                    grid[nx][ny] = grid[x][y] + 1

                    queue.append((nx, ny))

        
                    



                    





        