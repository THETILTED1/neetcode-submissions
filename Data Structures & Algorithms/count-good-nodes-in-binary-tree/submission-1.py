# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, root, high):
        if not root:
            return 0
        high = max(root.val, high)
        left = self.dfs(root.left, high)
        right = self.dfs(root.right, high)
        return (root.val >= high) + left + right
    def goodNodes(self, root: TreeNode) -> int:
        return self.dfs(root, int(-1e9))