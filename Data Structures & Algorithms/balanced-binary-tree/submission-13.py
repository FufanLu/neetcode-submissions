# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        max_diff = 0

        def dfs(node):
            nonlocal max_diff
            if not node:
                return 0
            
            if max_diff > 1:
                return 10
            
            left = dfs(node.left)
            right = dfs(node.right)

            max_diff = max(abs(left - right), max_diff)
                

            return max(left, right) + 1


        dfs(root)

        return max_diff <= 1
            
        