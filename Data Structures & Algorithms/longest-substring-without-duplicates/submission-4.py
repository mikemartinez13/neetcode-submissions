class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r=0

        if len(s) == 0:
            return 0
        elif len(s) == 1:
            return 1
        
        tracker = set()
        
        best = 0
        while r < len(s):
            while s[r] in tracker:
                tracker.remove(s[l])
                l+=1
            best = max(best, (r-l)+1)
            tracker.add(s[r])
            r+=1
        return best

        