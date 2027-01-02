class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:

        dist = [float('inf')] * n

        dist[src] = 0

        for _ in range(k + 1):
            temp = dist[:]

            for ui, vi, pi in flights:
                if dist[ui] == float('inf'):
                    continue

                if temp[vi] > dist[ui] + pi:
                    temp[vi] = dist[ui] + pi

            dist = temp

        return dist[dst] if dist[dst] != float('inf') else -1
 

        