class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        adjacent_list = defaultdict(list)

        for n1, n2 in edges:
            adjacent_list[n2].append(n1)
            adjacent_list[n1].append(n2)
        
        visited = set()

        def dfs(node, parent):

            if node in visited:
                return False

            visited.add(node)
            for child in adjacent_list[node]:
                if child != parent:
                    if not dfs(child, node):
                        return False

            return True


        if not dfs(0, -1):
            return False

        return True if len(visited) == n else False


        