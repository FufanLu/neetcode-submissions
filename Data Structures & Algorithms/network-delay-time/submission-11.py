class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        adjacent_list = defaultdict(list)
        for u, v, t in times:
            adjacent_list[u].append((t, v))

        heap = [(0, k)]

        visited = set()
        res = 0

        while heap:
            t, node = heapq.heappop(heap)
            if node in visited:
                continue
            
            visited.add(node)
            res = t

            for ti, vi in adjacent_list[node]:
                if vi not in visited:
                    heapq.heappush(heap, (ti + t, vi))


        return res if len(visited) == n else -1
            
        
        