class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        
        max_freq = 0

        for value in counter.values():
            max_freq = max(value, max_freq)

        buckets = [[] for _ in range(max_freq + 1)]
        for num, value in counter.items():
            buckets[value].append(num)

        ans = []

        for b in buckets[::-1]:
            for num in b:
                ans.append(num)
                if len(ans) == k:
                    return ans



        
        