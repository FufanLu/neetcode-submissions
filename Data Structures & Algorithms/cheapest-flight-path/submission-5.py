class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        
        spend = [float('inf')] * n

        spend[src] = 0
        for _ in range(k + 1):
            temp = spend[:]

            for s, d, p in flights:
                if spend[s] == float('inf'):
                    continue

                temp[d] = min(temp[d], spend[s] + p)

            spend = temp

        return spend[dst] if spend[dst] != float('inf') else -1
                



            
