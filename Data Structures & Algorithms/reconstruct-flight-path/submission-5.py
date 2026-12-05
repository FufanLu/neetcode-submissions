class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:

        adjacent_list = defaultdict(list)

        for src, tar in tickets:
            adjacent_list[src].append(tar)

        for targets in adjacent_list.values():
            targets.sort(reverse = True)

        ans = []
        def dfs(src):
            while adjacent_list[src]:
                dfs(adjacent_list[src].pop())

            ans.append(src)

        dfs("JFK")

        return ans[::-1]

        
        