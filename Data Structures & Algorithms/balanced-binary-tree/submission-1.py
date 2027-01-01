# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, root):
        if not root:
            return 0, True
        
        h1, g1 = self.dfs(root.left)
        #print(root.val, h1, g1)
        if not g1:
            return 0, False
        h2, g2 = self.dfs(root.right)
        #print(root.val, h2, g2)
        if not g2:
            return 0, False
        
        #print("ret", root.val, (1 + max(h1, h2)), (abs(h1 - h2) > 1))
        return (1 + max(h1, h2)), (abs(h1 - h2) <= 1)

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        h, g = self.dfs(root)
        return g
        