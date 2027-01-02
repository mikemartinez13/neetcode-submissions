class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        total = len(nums1) + len(nums2)
        half = total // 2 # number of elements in left partition
        # here, A will be the smaller of the two arrays
        if len(B) < len(A):
            A, B = B, A

        l =0
        r = len(A)-1
        while True:
            i = (l+r) // 2 # A
            j = half - i - 2

            Aleft = A[i] if i>=0 else float("-infinity")
            Aright = A[i+1] if (i+1) < len(A) else float("infinity")# technically out of bounds, so use -inf or inf for bounds 
            Bleft = B[j] if j>=0 else float("-infinity")
            Bright = B[j+1] if (j+1) < len(B) else float("infinity")

            if Aleft <= Bright and Bleft <= Aright:
                # partition is correct
                if total % 2 == 1:
                    return min(Aright, Bright)
                else:
                    return (max(Aleft, Bleft) + min(Aright, Bright))/2
            elif Aleft > Bright: # too many elements from A
                # partition is not correct
                r = i-1
            else:
                l = i+1
    
