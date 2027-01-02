class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        if not times:
            return 0

        adj_list = defaultdict(list)
        for ui, vi, ti in times:
            adj_list[ui].append((ti, vi))
        visited = set()
        heap = []
        heap.append((0, k))

        time = 0
        while heap:
            ti, vi = heapq.heappop(heap)
            if vi in visited:
                continue

            visited.add(vi)
            time = max(ti, time)

            for need, neighbor in adj_list[vi]:
                if neighbor not in visited:
                    heapq.heappush(heap, (ti + need, neighbor))
        
        return time if len(visited) == n else -1



        