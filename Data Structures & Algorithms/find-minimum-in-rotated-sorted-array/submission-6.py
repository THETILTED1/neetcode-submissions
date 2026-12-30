class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums)

        while l < r:
            m = l + (r - l) // 2
            if nums[m] < nums[0]:
                r = m
            else:
                l = m + 1

        return nums[r % len(nums)]