class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        father = {}
        for i in range(n):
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
                return True

            father[f1] = f2

            return False

        count = 0
        for n1, n2 in edges:
            if not join(n1, n2):
                count += 1

        return n - count

        


