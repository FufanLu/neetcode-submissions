class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        max_area = 0

        while left < right:
            if heights[left] < heights[right]:
                curr = heights[left] * (right - left)
                max_area = max(max_area, curr)
                left += 1
            else:
                curr = heights[right] * (right - left)
                max_area = max(max_area, curr)
                right -= 1

        return max_area
        