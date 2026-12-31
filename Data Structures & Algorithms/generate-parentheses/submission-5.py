class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        left = 0
        right = 0

        ans = []
        path = []

        def backTracking():
            nonlocal left, right
            if len(path) == 2 * n:
                ans.append(''.join(path[:]))
                return

            if left < n:
                path.append('(')
                left += 1
                backTracking()
                left -= 1
                path.pop()

            if right < left:
                path.append(')')
                right += 1
                backTracking()
                path.pop()
                right -= 1

        backTracking()

        return ans

        