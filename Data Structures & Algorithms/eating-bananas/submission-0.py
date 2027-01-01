class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        # insight is that hours is >= num piles
        # so iterate over 1,2,3,4,5,...,max

        l = 1
        r = max(piles)
        ans = r # if we don't iterate over the loop, the answer is the max

        def get_sum(k):
            res = 0
            for i in range(len(piles)):
                res += -(-piles[i] // k)
            return res

        while l <= r:
            k = (l+r) // 2
            summ = get_sum(k)
            print("k:", k, "sum:", summ)
            if summ <= h:
                ans = k # update the answer, since this k works
                r = k-1 # move window to left since we want to find smaller
            else:
                l = k+1
            
        return ans
            



