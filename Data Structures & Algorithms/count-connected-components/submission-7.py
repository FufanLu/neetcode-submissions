class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        father = {}
        count = 0

        for i in range(n):
            father[i] = i

        def find(node):
            if father[node] == node:
                return node

            father[node] = find(father[node])
            return father[node]

        
        def join(n1, n2):
            nonlocal count

            f1 = find(n1)
            f2 = find(n2)

            if f1 == f2:
                return
            
            father[f1] = f2
            count += 1


        for n1, n2 in edges:
            join(n1, n2)

        
        return n - count
        