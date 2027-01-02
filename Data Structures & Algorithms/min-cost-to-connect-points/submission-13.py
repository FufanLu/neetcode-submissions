class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:

        heap = []
        heap.append([0, 0])
        visited = set()

        time = 0

        while heap:
            cost, index = heapq.heappop(heap)

            if index in visited:
                continue

            visited.add(index)
            time += cost

            for i in range(len(points)):
                if i not in visited:
                    distance = abs(points[index][0] - points[i][0]) + abs(points[index][1] - points[i][1])

                    heapq.heappush(heap, (distance, i))
        
        return time


        
        