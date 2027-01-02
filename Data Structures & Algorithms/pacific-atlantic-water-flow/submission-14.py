class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        m = len(heights)
        n = len(heights[0])


        pac = set()
        atl = set()

        for i in range(m):
            pac.add((i, 0))
            atl.add((i, n - 1))

        for i in range(n):
            pac.add((0, i))
            atl.add((m - 1, i))

        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        def bfs(visited):
            queue = deque(visited)

            while queue:
                x, y = queue.popleft()
                for dx, dy in dirs:
                    nx = dx + x
                    ny = dy + y

                    if 0 <= nx < m and 0 <= ny < n and heights[nx][ny] >= heights[x][y] and (nx, ny) not in visited:
                        visited.add((nx, ny))
                        queue.append((nx, ny))

        bfs(atl)
        bfs(pac)

        return [[x, y] for x, y in atl & pac]



                    


