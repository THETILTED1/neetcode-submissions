class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for t in strs:
            s += str(len(t))
            s += '#'
            s += t
        return s

    def decode(self, s: str) -> List[str]:
        id = 0
        res = []
        while id < len(s):
            x = s.find('#', id)
            l = int(s[id:x])
            res.append(s[x+1:x+l+1])
            id += (x - id + l + 1)
        return res
