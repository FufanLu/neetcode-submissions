class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:

        adj_list = defaultdict(list)

        for ui, vi in tickets:
            adj_list[ui].append(vi)

        for des in adj_list.values():
            des.sort(reverse = True)

        ans = []
        def dfs(node):
            while adj_list[node]:
                dfs(adj_list[node].pop())

            ans.append(node)

        dfs("JFK")

        return ans[::-1]
            
            
        