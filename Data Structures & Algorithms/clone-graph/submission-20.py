"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None


        old_to_new = {}

        def dfs(node):
            
            old_to_new[node] = Node(node.val)
            new = old_to_new[node]

            for neigh in node.neighbors:
                if neigh not in old_to_new:
                    dfs(neigh)
                
                new.neighbors.append(old_to_new[neigh])
            
        dfs(node)

        return old_to_new[node]
        