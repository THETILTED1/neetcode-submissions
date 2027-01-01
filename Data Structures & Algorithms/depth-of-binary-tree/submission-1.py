# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, root):
        if root:
            return 1 + max(self.dfs(root.left), self.dfs(root.right))
        return 0
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return self.dfs(root)