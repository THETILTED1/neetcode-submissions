class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        t = temperatures
        n = len(t)
        s = [0]
        r = [0] * n
        for i in range(1, n):
            while s and t[s[-1]] < t[i]:
                r[s[-1]] = i - s[-1]
                s.pop()
            s.append(i)
        return r