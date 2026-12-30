# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def isValid(p, q):
            if not p and not q:
                return True

            if not p or not q:
                return False

            if p.val != q.val:
                return False

            left = isValid(p.left, q.left)
            right = isValid(p.right, q.right)
            
            if left and right:
                return True
            else:
                return False


        found = False
        def dfs(node):
            nonlocal found
            if not node:
                return False

            if found:
                return True
            
            if isValid(node, subRoot):
                found = True
                return True

            left = dfs(node.left)
            right = dfs(node.right)

            return left or right

        return dfs(root)
        