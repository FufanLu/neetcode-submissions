class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        INF = 2147483647

        m = len(grid)
        n = len(grid[0])

        queue = deque()

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    queue.append((0, i, j))

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        while queue:
            num, x, y = queue.popleft()

            for dx, dy in directions:
                new_x = dx + x
                new_y = dy + y

                if 0 <= new_x < m and 0 <= new_y < n:
                    if grid[new_x][new_y] == INF:
                        grid[new_x][new_y] = num + 1
                        queue.append((grid[new_x][new_y], new_x, new_y))




        