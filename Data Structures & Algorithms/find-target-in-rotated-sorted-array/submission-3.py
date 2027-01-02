class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # first find minimum index of array
        l, r = 0, len(nums) - 1
        while l < r:
            m = (l + r) // 2
            
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m # however, m thrown away, so check first if minimum
        
        minidx = l

        #now that we have minidx, use to know what to search.
        if minidx > 0 and target >= nums[0]:
            l=0 # have to be careful if minidx = 0 here
            r=minidx-1
        else:
            l=minidx # the index of the min
            r=len(nums)-1 # right side

        while l<=r:
            m = (l+r)//2
            if nums[m] == target:
                return m
            elif target < nums[m]:
                r = m-1
            else:
                l=m+1
        
        return -1
