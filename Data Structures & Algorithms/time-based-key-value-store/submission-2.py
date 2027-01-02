class TimeMap:

    def __init__(self):
        self.db = {} # dict of 

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.db:
            self.db[key] = []
        self.db[key].append((timestamp, value))


    def get(self, key: str, timestamp: int) -> str:
        times = self.db.get(key,None)
        if times is None:
            return ""
        ans = ""
        l = 0
        r = len(times)-1 # this is an index, so this is fine
        while l <= r:
            m = (l+r) //2

            if times[m][0] <= timestamp:
                # then this works, store it
                ans = times[m][1]
                l=m+1
            else:
                r=m-1

        return ans


