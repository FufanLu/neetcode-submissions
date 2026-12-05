class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:

        spend = 0

        heap = [(0, 0)]
        visited = set()

        while heap:

            money, index = heapq.heappop(heap)
            if index in visited:
                continue
            spend += money

            visited.add(index)

            for i in range(len(points)):
                if i not in visited:
                    distance = abs(points[index][0] - points[i][0]) + abs(points[index][1] - points[i][1])
                    heapq.heappush(heap, (distance, i))


        return spend
            


        