class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        l, r = 0, n - 1
        best = 0
        while l < r:
            val = min(heights[l], heights[r]) * (r - l)
            best = max(val, best)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        return best