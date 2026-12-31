from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_dict = Counter(s1)
        
        count = {}
        l=0

        for r in range(len(s2)):
            count[s2[r]] = count.get(s2[r],0) +1 
            
            if s1_dict.items() == count.items():
                return True 
            
            while (count.get(s2[r],0) > s1_dict.get(s2[r],0)):
                count[s2[l]]-=1
                if count[s2[l]] == 0:
                    count.pop(s2[l])
                l+=1
       
        return False
            