class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0

        queue = deque()
        m = len(grid)
        n = len(grid[0])

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    fresh += 1
                elif grid[i][j] == 2:
                    queue.append((i, j, 0))

        if fresh == 0:
            return 0

        if not queue:
            return -1
        
        time = 0
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        while queue:
            x, y, ti = queue.popleft()

            time = max(time, ti)
            for dx, dy in dirs:
                nx = dx + x
                ny = dy + y

                if 0 <= nx < m and 0 <= ny < n:
                    if grid[nx][ny] == 1:
                        grid[nx][ny] = 2
                        fresh -= 1
                        queue.append((nx, ny, ti + 1))

        return time if fresh == 0 else -1


        