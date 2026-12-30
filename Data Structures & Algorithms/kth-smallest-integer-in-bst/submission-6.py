# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        ans = float('inf')


        def dfs(node):
            nonlocal count, ans
            if not node:
                return None
            
            if count == k:
                return 

            dfs(node.left)
            if count == k:
                return
                
            count += 1
            if count == k:
                ans = node.val
                return 

            dfs(node.right)

        dfs(root)

        return ans

