class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if len(edges) != n - 1:
            return False

        adj = defaultdict(list)
        for n1, n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)

        visited = set()

        
        def dfs(node):
            if node in visited:
                return

            visited.add(node)

            for child in adj[node]:
                if child not in visited:
                    dfs(child)

        dfs(0)
        return True if len(visited) == n else False
        