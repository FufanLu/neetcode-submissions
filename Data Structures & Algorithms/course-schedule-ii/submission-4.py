class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        in_degree = [0] * numCourses

        adj = defaultdict(list)

        for a, b in prerequisites:
            adj[b].append(a)
            in_degree[a] += 1

        queue = deque()

        for i in range(numCourses):
            if in_degree[i] == 0:
                queue.append(i)

        ans = []
        while queue:
            course = queue.popleft()
            ans.append(course)

            for can in adj[course]:
                in_degree[can] -= 1
                if in_degree[can] == 0:
                    queue.append(can)

        return ans if len(ans) == numCourses else []