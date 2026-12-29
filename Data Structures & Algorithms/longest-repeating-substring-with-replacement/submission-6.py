class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        counter = defaultdict(int)

        left = 0
        longst = 0
        max_fraq = 0

        for right in range(len(s)):
            counter[s[right]] += 1
            max_fraq= max(max_fraq, counter[s[right]])

            while right - left + 1 - max_fraq > k:
                counter[s[left]] -= 1
                left += 1
            
            longst = max(longst, right - left + 1)

        return longst


        