# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        s=[[root,1]]
        r=0
        while s:
            a,b=s.pop()
            if a:
                s.append([a.left,b+1])
                s.append([a.right,b+1])
                r=max(r,b)
        return r