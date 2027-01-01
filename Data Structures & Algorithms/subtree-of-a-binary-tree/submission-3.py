# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def serialize(self, root, res):
        if not root:
            res.append(int(1e9))
            return
        res.append(root.val)
        self.serialize(root.left, res)
        self.serialize(root.right, res)

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        a = []
        b = []
        self.serialize(root, a)
        self.serialize(subRoot, b)

        lps = [0] * len(b)
        j = 0
        for i in range(1, len(b)):
            while j > 0 and b[i] != b[j]:
                j = lps[j - 1]
            
            if b[i] == b[j]:
                j += 1
            
            lps[i] = j
        
        j = 0
        for i in range(len(a)):
            while j > 0 and a[i] != b[j]:
                j = lps[j - 1]
            
            if a[i] == b[j]:
                j += 1
            
            if j == len(b):
                return True

        return False

        