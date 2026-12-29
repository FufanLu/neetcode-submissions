class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:

        heights = [0] + heights + [0]

        stack = []
        max_area = 0

        for i in range(len(heights)):
            while stack and heights[stack[-1]] > heights[i]:
                mid = heights[stack.pop()]
                left = stack[-1]
                right = i

                curr_area = (right - left - 1) * mid
                max_area = max(max_area, curr_area)

            stack.append(i)

        return max_area
        