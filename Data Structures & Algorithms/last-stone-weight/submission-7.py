class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        new = [-x for x in stones]
        heapq.heapify(new)


        while new:
            if len(new) <= 1:
                break

            s1 = -heapq.heappop(new)
            s2 = -heapq.heappop(new)

            if s1 == s2:
                continue

            new_num = -abs(s1 - s2)
            heapq.heappush(new, new_num)

        return -new[0] if new else 0
        