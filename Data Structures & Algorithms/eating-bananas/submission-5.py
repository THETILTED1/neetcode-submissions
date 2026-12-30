class Solution:
    def sim(self, piles, v):
        s = 0
        for p in piles:
            s += -(p // -v)
        return s

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles) + 1

        while l < r:
            m = l + (r - l) // 2
            if self.sim(piles, m) <= h:
                r = m
            else:
                l = m + 1
        
        return r
