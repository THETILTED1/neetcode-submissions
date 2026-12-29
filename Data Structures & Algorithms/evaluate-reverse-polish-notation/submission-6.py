class Solution:
    def calc(self, a, b, op):
        if op == '+':
            return a + b
        if op == '-':
            return a - b
        if op == '*':
            return a * b
        return int(a / b)
        #sa = (a > 0) - (a < 0)
        #sb = (b > 0) - (b < 0)
        #return abs(a) // abs(b) * sa * sb

    def evalRPN(self, tokens: List[str]) -> int:
        s = []
        for t in tokens:
            if t not in '+-*/':
                s.append(int(t))
            else:
                b = s.pop()
                a = s.pop()
                s.append(self.calc(a, b, t))
                #print(a, b, t, s[-1])
        
        return s[0]