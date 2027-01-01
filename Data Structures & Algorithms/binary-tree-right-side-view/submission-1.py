# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        q = deque()
        q.append(root)
        res = []
        while q:
            m = len(q)
            for i in range(m):
                u = q.popleft()
                if i == m - 1:
                    res.append(u.val)
                if u.left:
                    q.append(u.left)
                if u.right:
                    q.append(u.right)
        
        return res