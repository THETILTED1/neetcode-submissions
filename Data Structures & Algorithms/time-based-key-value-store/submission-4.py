class TimeMap:

    def __init__(self):
        self.data = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.data[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.data:
            return ""
        u = self.data[key]
        l, r = 0, len(u)
        while l < r:
            m = l + (r - l) // 2
            if u[m][0] > timestamp:
                r = m
            else:
                l = m + 1
        if r == 0:
            return ""
        return u[r - 1][1]
        

