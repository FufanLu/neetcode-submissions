class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:

        money = [float('inf')] * n
        money[src] = 0
        for _ in range(k + 1):
            temp = money[:]
            for s, t, w in flights:
                if money[s] == float('inf'):
                    continue

                if temp[t] > money[s] + w:
                    temp[t] =  money[s] + w

            money = temp

        return money[dst] if money[dst] != float('inf') else -1


                

        


                

        
        