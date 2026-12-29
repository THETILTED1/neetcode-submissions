class Solution:
    def check(self, a, b):
        for k, v in b.items():
            if v < a[k]:
                return False
        return True
    def minWindow(self, s: str, t: str) -> str:
        a = defaultdict(int)
        b = defaultdict(int)
        for c in t:
            a[c] += 1
            b[c] = 0
        l = 0
        res = ""
        x, y = 0, 0
        len = int(1e9)
        for r, c in enumerate(s):
            b[c] += 1
            if a[c] > 0:
                while self.check(a, b):
                    while a[s[l]] == 0:
                        b[s[l]] -= 1
                        l += 1
                    if r - l + 1 < len:
                        len = r - l + 1
                        x = l
                        y = r + 1
                    b[s[l]] -= 1
                    l += 1
        
        return s[x:y]
            
            
