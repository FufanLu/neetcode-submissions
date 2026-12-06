class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjacent_list = defaultdict(list)
        for ui, vi, ti in times:
            adjacent_list[ui].append((ti, vi))

        visited = set()

        heap = [(0, k)]
        ti = 0

        while heap:
            nt, node = heapq.heappop(heap)
            if node in visited:
                continue
            visited.add(node)


            ti = max(nt, ti)
            for t, vi in adjacent_list[node]:
                heapq.heappush(heap, ((nt + t, vi)))

        return ti if len(visited) == n else -1





        