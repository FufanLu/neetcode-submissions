class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        queue = deque()

        ans = []

        for idx, num in enumerate(nums):
            while queue and nums[queue[-1]] < num:
                queue.pop()

            while queue and queue[0] <= idx - k:
                queue.popleft()

            queue.append(idx)

            if idx >= k - 1:
                ans.append(nums[queue[0]])

        return ans

            
        