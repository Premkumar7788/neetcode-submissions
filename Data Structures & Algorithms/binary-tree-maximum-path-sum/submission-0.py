# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        r1=[root.val]
        def abc(root):
            if not root:
                return 0
            l=abc(root.left)
            r=abc(root.right)
            lm=max(l,0)
            rm=max(r,0)
            r1[0]=max(r1[0],root.val+lm+rm)
            return root.val+max(lm,rm)
        abc(root)
        return r1[0]