class Solution:
    def isValid(self, s: str) -> bool:
        t = []
        pair = {')':'(', ']':'[','}':'{'}
        for c in s:
            if c in pair:
                if not t or t[-1] != pair[c]:
                    return False
                t.pop()
            else :
                t.append(c)
        return not t