class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        tracker = {}
        l = 0
        maxlen = 0
        
        def getFreq(dicti):
            maxFreq = 0
            for val in dicti.values():
                maxFreq = max(maxFreq, val)
            return maxFreq
        
        
        for r in range(len(s)):
            sub = s[l:r+1]
            tracker[s[r]] = tracker.get(s[r],0)+1
            if len(sub) - getFreq(tracker) <= k:
                maxlen = len(sub)
            else:
                tracker[s[l]]-=1
                l+=1
        return maxlen

            
        