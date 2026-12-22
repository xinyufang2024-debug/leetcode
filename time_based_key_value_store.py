class TimeMap:

    def __init__(self):
        self.map: dict[str, list[list[int]]] = {} # or use a tuple of two lists: tuple[list[int], list[str]]
        # store the times and values for a given key each in a list

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.map:
            self.map[key] = [[timestamp], [value]]
        else:
            self.map[key][0].append(timestamp)
            self.map[key][1].append(value)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.map:
            return ""
        times = self.map[key][0]
        values = self.map[key][1]
        assert times
        # binary search times
        left = 0
        right = len(times) - 1
        if timestamp < times[left]:
            return ""        
        if timestamp >= times[right]:
            return values[right]
        while right - left > 1:
            mid = left + (right - left)//2
            if timestamp < times[mid]:
                right = mid
            else:
                left = mid
            # at the end of each iteration, we have times[left] <= timestamp < times[right] and right - left is half of before
        return values[left]


# Your TimeMap object will be instantiated and called as such:
obj = TimeMap()
obj.set("1", "foo", 100)
obj.set("1", "bar", 200)
# print(obj.map[1][0])
param_2 = obj.get("1",101)
print(param_2)