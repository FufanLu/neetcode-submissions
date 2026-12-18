class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:

        heap = [(0, 0)]

        spend = 0
        visited = set()

        while heap:
            money, index = heapq.heappop(heap)

            if index in visited:
                continue

            spend += money
            visited.add(index)

            for i in range(len(points)):
                if i not in visited:
                    need = abs(points[i][0] - points[index][0]) + abs(points[i][1] - points[index][1])
                    heapq.heappush(heap, (need, i))

        return spend
                

            
            

        
        