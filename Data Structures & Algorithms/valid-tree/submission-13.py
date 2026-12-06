class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if len(edges) != n - 1:
            return False

        visited = set()


        father = defaultdict(int)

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
                return False

            father[f1] = f2
            return True

        
        for n1, n2 in edges:
            if not join(n1, n2):
                return False

            visited.add(n1)
            visited.add(n2)


        return True
            

            

        