class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:

        adj = defaultdict(list)

        for src, tar in tickets:
            adj[src].append(tar)

        for row in adj:
            adj[row].sort(reverse = True)

        ans = []

        def dfs(airport):
            while adj[airport]:
                dfs(adj[airport].pop())
            
            ans.append(airport)

        dfs('JFK')

        return ans[::-1]

        

        