class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        adj = defaultdict(list)


        for ui, vi, ti in times:
            adj[ui].append((ti, vi))

        heap = [(0, k)]
        visited = set()
        res = 0
        while heap:
            ti, node = heapq.heappop(heap)
            if node in visited:
                continue
            
            
            visited.add(node)
            res = max(res, ti)

            if len(visited) == n:
                break
        
            for need, vi in adj[node]:
                if vi not in visited:
                    heapq.heappush(heap, (ti + need, vi))

        return res if len(visited) == n else -1



                