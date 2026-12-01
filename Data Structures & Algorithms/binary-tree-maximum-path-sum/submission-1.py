# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        pre_max = float('-inf')

        def dfs(node):
            nonlocal pre_max

            if not node:
                return 0

            left = max(dfs(node.left), 0)
            right = max(dfs(node.right), 0)

            pre_max = max(pre_max, left + right + node.val)


            return max(left, right) + node.val

        dfs(root)


        return pre_max
        
        
        