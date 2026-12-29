class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        l = 0
        cts = defaultdict(int)
        for r, c in enumerate(s):
            cts[c] += 1
            while cts[c] > 1:
                cts[s[l]] -= 1
                l += 1
            res = max(r - l + 1, res)
        return res

