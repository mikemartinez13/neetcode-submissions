class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums)-1
        ans = nums[r]

        while l <= r:
            if nums[l] < nums[r]: # covers if we are in an already sorted subarray
                ans = min(ans, nums[l])
                break
            # here is the unsorted array case
            m = (l+r)//2
            ans = min(ans, nums[m])

            if nums[m] >= nums[l]:
                l = m+1 # search right
            else:
                r = m-1 # search left

        return ans