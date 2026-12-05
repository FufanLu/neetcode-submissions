class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        heap = [(grid[0][0], 0, 0)]
        res = 0
        directions =[(-1, 0), (1, 0), (0, -1), (0, 1)]
        visited = set()

        while heap:
            time, x, y = heapq.heappop(heap)

            if (x, y) in visited:
                continue

            visited.add((x, y))
            res = max(time, res)

            if x == m - 1 and y == n - 1:
                return res

            for dx, dy in directions:
                new_x = x + dx
                new_y = y + dy

                if 0 <= new_x < m and 0 <= new_y < n:
                    heapq.heappush(heap, (grid[new_x][new_y], new_x, new_y))

        return res



        