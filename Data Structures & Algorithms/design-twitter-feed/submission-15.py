class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)
        self.follower = defaultdict(set)
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))

        

    def getNewsFeed(self, userId: int) -> List[int]:
        users = self.follower[userId] | {userId}
        heap = []
        for u in users:
            for ti, tw in self.tweets[u][-10:]:
                heapq.heappush(heap, (ti, tw))

                if len(heap) > 10:
                    heapq.heappop(heap)
        
        heap.sort(reverse = True)

        return [tw for _, tw in heap]
        

    
        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follower[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follower[followerId].discard(followeeId)
        
