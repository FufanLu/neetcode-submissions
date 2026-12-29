class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        left = 1
        right = max(piles)

        def days(eat):
            total = 0
            for p in piles:
                if p % eat != 0:
                    total += (p // eat + 1)

                else:
                    total += (p // eat)

            return total <= h

        best = right
        while left <= right:
            mid = (right - left) // 2 + left

            if days(mid):
                best = mid
                right = mid - 1
            else:
                left = mid + 1

        return best
