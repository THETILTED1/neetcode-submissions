class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        cts = [0] * 26
        l = 0
        for r, c in enumerate(s):
            cts[ord(c) - ord('A')] += 1
            while (r - l + 1) - max(cts) > k:
                cts[ord(s[l]) - ord('A')] -= 1
                l += 1
            res = max(r - l + 1, res)
        
        return res