class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        heap = []

        counter = Counter(tasks)

        for t, c in counter.items():
            heap.append((-c, t))

        heapq.heapify(heap)

        queue = deque()

        time = 0

        while heap or queue:

            time += 1

            if heap:
                c, t = heapq.heappop(heap)
                c += 1
                if c != 0:
                    queue.append((c, time + n, t))

            while queue and time >= queue[0][1]:
                c, _, t = queue.popleft()
                heapq.heappush(heap, (c, t))
            

        return time



        