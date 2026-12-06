class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""

        values = self.store.get(key)
        left, right = 0, len(values)

        while left < right:
            mid = left + (right - left) // 2

            if values[mid][0] <= timestamp:
                left = mid + 1
            else:
                right = mid
        if left == 0:
            return ""
        return values[left - 1][1]


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)
