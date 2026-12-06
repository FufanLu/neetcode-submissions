sys.setrecursionlimit(10 ** 6)

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m = len(heights)
        n = len(heights[0])
        pac = set()
        atl = set()
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def dfs(x, y, visited):
            if (x, y) in visited:
                return 
            visited.add((x, y))
            for dx, dy in directions:
                nx = dx + x
                ny = dy + y

                if 0 <= nx < m and 0 <= ny < n and heights[nx][ny] >= heights[x][y]:
                    dfs(nx, ny, visited)

        for i in range(n):
            dfs(0, i, pac)
            dfs(m-1, i, atl)

        for j in range(m):
            dfs(j, 0, pac)
            dfs(j, n-1, atl)

        ans = []

        for loc in pac:
            if loc in atl:
                ans.append([loc[0], loc[1]])

        return ans
                    

            
        

