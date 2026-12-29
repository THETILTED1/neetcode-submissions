class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        a = [0] * 26
        b = [0] * 26
        n, m = len(s1), len(s2)
        for c in s1:
            a[ord(c) - ord('a')] += 1
        for c in s2[:n-1]:
            b[ord(c) - ord('a')] += 1
        
        for r in range(n - 1, len(s2)):
            b[ord(s2[r]) - ord('a')] += 1
            if r >= n:
                b[ord(s2[r - n]) - ord('a')] -= 1
            if a == b:
                return True
            

        return False;