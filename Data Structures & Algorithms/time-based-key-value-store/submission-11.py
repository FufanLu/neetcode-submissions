class TimeMap:

    def __init__(self):
        self.time_map = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.time_map:
            self.time_map[key] = [(value, timestamp)]
        else:
            self.time_map[key].append((value, timestamp))
        

    def get(self, key: str, timestamp: int) -> str:

        if key not in self.time_map:
            return ""

        values = self.time_map[key]

        left = 0
        right = len(values) - 1

        while left <= right:
            mid = (right - left) // 2 + left
            if values[mid][1] == timestamp:
                return values[mid][0]

            elif values[mid][1] < timestamp:
                left = mid + 1
            
            else:
                right = mid - 1

        return values[right][0] if values[right][1] < timestamp else ""
        
