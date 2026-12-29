class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        n = len(nums)
        li = -1
        for i in range(0, n - 2):
            l, r = i + 1, n - 1
            if li > -1 and nums[li] == nums[i]:
                continue
            while l < r:
                s = nums[l] + nums[r] + nums[i]
                if s < 0:
                    l += 1
                elif s > 0:
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    nl = nums[l]
                    nr = nums[r]
                    li = i
                    while l < r and nums[l] == nl:
                        l += 1
                    while l < r and nums[r] == nr:
                        r -= 1

        return res

