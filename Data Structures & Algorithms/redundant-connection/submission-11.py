class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)

        father = {}
        for i in range(1, n + 1):
            father[i] = i
        
        def find(node):
            if father[node] == node:
                return node

            father[node] = find(father[node])

            return father[node]
        

        def join(n1, n2):
            f1 = find(n1)
            f2 = find(n2)

            if f1 == f2:
                return False

            father[f1] = f2

            return True

        
        for n1, n2 in edges:
            if not join(n1, n2):
                return [n1, n2]

        