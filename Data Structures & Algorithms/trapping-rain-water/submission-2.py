class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        l, r = 0, n - 1
        res = 0

        lm, rm = 0, 0

        while l < r:
            if height[l] <= height[r]:
                if height[l] < lm:
                    res += lm - height[l]
                lm = max(lm, height[l])
                l += 1
            else:
                if height[r] < rm:
                    res += rm - height[r]
                rm = max(rm, height[r])
                r -= 1
        
        return res