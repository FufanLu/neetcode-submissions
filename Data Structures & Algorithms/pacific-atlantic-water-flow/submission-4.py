class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        if not heights or not heights[0]:
            return []
        
        m, n = len(heights), len(heights[0])
        pacific = [[False] * n for _ in range(m)]
        atlantic = [[False] * n for _ in range(m)]
        
        # 使用 BFS 进行反向搜索
        def bfs(starts, reachable):
            from collections import deque
            q = deque(starts)
            for r, c in starts:
                reachable[r][c] = True
            
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            while q:
                r, c = q.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    # 在边界内，未访问过，且高度大于等于当前格子（反向水流规则）
                    if 0 <= nr < m and 0 <= nc < n and not reachable[nr][nc] and heights[nr][nc] >= heights[r][c]:
                        reachable[nr][nc] = True
                        q.append((nr, nc))
        
        # 太平洋的边界：第一行和第一列
        pacific_starts = [(0, j) for j in range(n)] + [(i, 0) for i in range(m)]
        # 大西洋的边界：最后一行和最后一列
        atlantic_starts = [(m - 1, j) for j in range(n)] + [(i, n - 1) for i in range(m)]
        
        bfs(pacific_starts, pacific)
        bfs(atlantic_starts, atlantic)
        
        # 收集同时能到达两个大洋的格子
        result = []
        for i in range(m):
            for j in range(n):
                if pacific[i][j] and atlantic[i][j]:
                    result.append([i, j])
                    
        return result

        
        