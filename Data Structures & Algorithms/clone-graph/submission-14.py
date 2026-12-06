"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        queue = deque([node])
        old_to_new = {}

        while queue:
            old = queue.popleft()
            if old not in old_to_new:
                old_to_new[old] = Node(old.val)

            for neigh in old.neighbors:
                if neigh not in old_to_new:
                    old_to_new[neigh] = Node(neigh.val)
                    queue.append(neigh)

                old_to_new[old].neighbors.append(old_to_new[neigh])

        return old_to_new[node]
