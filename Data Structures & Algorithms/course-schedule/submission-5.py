class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        in_degree = [0] * numCourses

        adj = defaultdict(list)

        for a, b in prerequisites:
            adj[b].append(a)
            in_degree[a] += 1

        queue = deque()

        for i in range(numCourses):
            if in_degree[i] == 0:
                queue.append(i)

        while queue:
            course = queue.popleft()

            for can in adj[course]:
                in_degree[can] -= 1
                if in_degree[can] == 0:
                    queue.append(can)

        for num in in_degree:
            if num != 0:
                return False

        return True