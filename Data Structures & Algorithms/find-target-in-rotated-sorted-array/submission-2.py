class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l, r = 0, n
        while l < r:
            m = l + (r - l) // 2
            if nums[m] < nums[0]:
                r = m
            else:
                l = m + 1
        
        l = r
        r += n
        while l < r:
            m = l + (r - l) // 2
            if nums[m % n] >= target:
                r = m
            else:
                l = m + 1
        
        r %= n
        if nums[r] != target:
            return -1
        return r;