class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        heap = []

        for x, y in points:
            length = (x ** 2 + y ** 2) ** 0.5
            heapq.heappush(heap, (-length, [x, y]))
            if len(heap) > k:
                heapq.heappop(heap)
        
        return [point for length, point in heap]
            
        