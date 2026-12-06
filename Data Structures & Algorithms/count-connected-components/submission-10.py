class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        adjacent_list = defaultdict(list)
        for a, b in edges:
            adjacent_list[a].append(b)
            adjacent_list[b].append(a)

        count = 0
        visited = set()

        def dfs(curr, prev):
            
            visited.add(curr)

            for child in adjacent_list[curr]:
                if child != prev and child not in visited:
                    dfs(child, curr)


        for i in range(n):
            if i not in visited:
                count += 1
                dfs(i, -1)

        return count



        