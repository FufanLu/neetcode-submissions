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

        queue = deque([node])

        while queue:
            old = queue.popleft()
            if old not in old_to_new:
                old_to_new[old] = Node(node.val)
            new = old_to_new[old]

            for neigh in old.neighbors:
                if neigh not in old_to_new:
                    old_to_new[neigh] = Node(neigh.val)
                    queue.append(neigh)


                new.neighbors.append(old_to_new[neigh])

        return old_to_new[node]

            

        

        