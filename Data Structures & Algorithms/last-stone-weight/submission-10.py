class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []

        for s in stones:
            heap.append(-s)

        heapq.heapify(heap)

        while len(heap) >= 2:
            s1 = heapq.heappop(heap)
            s2 = heapq.heappop(heap)

            if s1 == s2:
                continue

            heapq.heappush(heap, -abs(s1 - s2))

        return -heap[0] if heap else 0
        

        
        