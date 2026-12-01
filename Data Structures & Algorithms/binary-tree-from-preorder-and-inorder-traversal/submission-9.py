# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        in_map = {}

        for idx, val in enumerate(inorder):
            in_map[val] = idx

        pre = 0
        
        def dfs(l, r):
            if l > r:
                return None
            nonlocal pre


            node = TreeNode(preorder[pre])
            mid = in_map[preorder[pre]]

            pre += 1

            node.left = dfs(l, mid - 1)
            node.right = dfs(mid + 1, r)

            return node

        return dfs(0, len(inorder) - 1)



        