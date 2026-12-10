# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def bfs(p,q):
            if not p and not q:
                return True
            if not p and q:
                return False
            if p and not q:
                return False
            pqr,pql=bfs(p.right,q.right),bfs(p.left,q.left)
            a=(p.val==q.val) and pqr and pql
            return a
        return bfs(p,q)