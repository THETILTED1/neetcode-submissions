class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        best = 0
        amt = 0
        for i in range(0, n - 1):
            d = prices[i + 1] - prices[i]
            amt = max(d, amt + d)
            best = max(amt, best)

        return max(best, 0)