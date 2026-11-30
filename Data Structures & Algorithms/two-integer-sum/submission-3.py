class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        vals = dict()
        for i, n in enumerate(nums):
            if target - n in vals:
                return [vals.get(target - n), i]
            else:
                vals[n] = i
        return []
        