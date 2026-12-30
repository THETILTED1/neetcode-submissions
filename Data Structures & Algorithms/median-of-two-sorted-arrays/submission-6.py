class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) < len(nums2):
            nums1, nums2 = nums2, nums1
        
        m1, m2 = len(nums1), len(nums2)

        target = (m1 + m2) // 2
        l, r = target - m2, target
        while l < r:
            m = (l + r) // 2
            if nums2[target - m - 1] <= nums1[m]:
                r = m
            else:
                l = m + 1

        j = target - r

        left1  = nums1[r - 1] if r > 0  else float('-inf')
        left2  = nums2[j - 1] if j > 0  else float('-inf')

        right1 = nums1[r]     if r < m1 else float('inf')
        right2 = nums2[j]     if j < m2 else float('inf')

        hi = min(right1, right2)
        if (m1 + m2) % 2 == 1:
            return hi
        return (max(left1, left2) + hi) / 2

        
    