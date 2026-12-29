class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = "".join(filter(str.isalnum, s))
        s = "".join(s.split())
        print(s)
        return s == "".join(reversed(s))