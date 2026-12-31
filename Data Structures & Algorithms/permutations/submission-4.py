class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        path = []
        ans = []

        visited = [False] * len(nums)

        def backTracking():
            if len(path) == len(nums):
                ans.append(path[:])
                return

            for i in range(len(nums)):
                if not visited[i]:

                    path.append(nums[i])
                    visited[i] = True
                    backTracking()

                    path.pop()
                    visited[i] = False

        backTracking()

        return ans
        