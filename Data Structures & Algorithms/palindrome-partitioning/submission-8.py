class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        ans = []
        path = []

        def backTracking(index):
            if index == len(s):
                ans.append(path[:])
                return

            for i in range(index, len(s)):
                subStr = s[index : i + 1]

                if subStr == subStr[::-1]:
                    path.append(subStr)
                    backTracking(i + 1)
                    path.pop()

        backTracking(0)
        return ans        