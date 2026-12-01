class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        heap = [-x for x in Counter(tasks).values()]

        heapq.heapify(heap)

        queue = deque()
        time = 0


        while heap or queue:
            time += 1

            if heap:
                cnt = heapq.heappop(heap)
                cnt += 1
                if cnt:
                    queue.append((cnt, time + n))

            while queue and queue[0][1] == time:
                cnt, time = queue.popleft()
                heapq.heappush(heap, cnt)

        return time
        