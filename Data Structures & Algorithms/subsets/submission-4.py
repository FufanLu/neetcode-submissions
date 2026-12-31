class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        ans = []
        path = []

        def backTracking(i):
            ans.append(path[:])

            if i == len(nums):
                return

            for idx in range(i, len(nums)):
                path.append(nums[idx])
                backTracking(idx + 1)
                path.pop()

        backTracking(0)

        return ans
        