class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:

        res = 0
        m = len(grid)
        n = len(grid[0])

        heap = [(grid[0][0], 0, 0)] # water height, x, y
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        visited = set()

        while heap:
            height, x, y = heapq.heappop(heap)

            if (x, y) in visited:
                continue

            visited.add((x, y))

            res = max(height, res)

            if x == m - 1 and y == n - 1:
                return res

            for dx, dy in dirs:
                nx = dx + x
                ny = dy + y

                if 0 <= nx < m and 0 <= ny < n and (nx, ny) not in visited:
                    heapq.heappush(heap, (grid[nx][ny], nx, ny))

            


        
        