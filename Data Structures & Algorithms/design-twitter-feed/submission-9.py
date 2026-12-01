class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)
        self.follower = defaultdict(set)
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))
        

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []

        for i in self.follower[userId] | {userId}:
            for tm, tw in self.tweets[i]:
                heapq.heappush(heap, (tm, tw))
                if len(heap) > 10:
                    heapq.heappop(heap)
        heap.sort()

        heap = heap[::-1]

        return [tw for tm, tw in heap]


        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follower[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follower[followerId].discard(followeeId)
        
