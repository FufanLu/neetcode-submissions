class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        new = set(nums)

        longst = 0

        for num in new:
            if num - 1 in new:
                continue

            curr = 0
            while num in new:
                curr += 1
                num += 1

            longst = max(longst, curr)

        return longst
        