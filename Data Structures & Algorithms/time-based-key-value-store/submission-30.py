class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key] = ((timestamp,value))
    def get(self, key: str, timestamp: int) -> str:
        
        values = [self.store.get(key,[])]
        res = 0

        l = 0
        r = len(values) - 1
        print(values)
        while l <= r:
            m = (l + r) // 2
            if values[m][0] <= timestamp:
                res = values[m][1]
                l = m + 1
            else:
                r = m - 1
        if res != 0:
            return res
        else:
            return None 