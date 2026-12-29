class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        best = 0
        s = []

        heights.append(0)
        for i, h in enumerate(heights):
            m = i
            while s and s[-1][1] >= h:
                u, v = s[-1]
                best = max((i - u) * v, best)
                m = u
                s.pop()

            s.append((m, h))
        
        return best