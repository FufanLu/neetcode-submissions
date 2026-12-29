class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""


        counter = Counter(t)


        missing = len(t)
        min_length = float('inf')
                
        start = 0
        left = 0

        for i in range(len(s)):
            if s[i] in counter:
                if counter[s[i]] > 0:
                    missing -= 1
                counter[s[i]] -= 1


            while missing == 0:
                if i - left + 1 < min_length:
                    min_length = i - left + 1
                    start = left

                if s[left] in counter:
                    counter[s[left]] += 1
                    if counter[s[left]] > 0:
                        missing += 1
                left += 1
            
        return '' if min_length == float('inf') else s[start : start + min_length]





        
        