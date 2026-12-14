class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)
        
    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append([value, timestamp]) 
        
    def get(self, key: str, timestamp: int) -> str:
        
        res, values = "", self.store.get(key, [])
        # values = [[a, 1], [b, 2], [c, 4], [d, 6], [e, 8], [f, 10]]
        # timestamp = 5

        # Binary Search for the largest timestamp <= target timestamp
        l, r = 0, len(values) - 1
        while l <= r:
            mid = (l + r) // 2
            if values[mid][1] <= timestamp:
                res = values[mid][0]  # Found a valid candidate, save it
                l = mid + 1           # Search right for a closer/larger timestamp
            else:
                r = mid - 1           # Search left for smaller timestamps

        return res



        
