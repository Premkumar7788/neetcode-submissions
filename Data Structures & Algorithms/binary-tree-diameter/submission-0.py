# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        r1=[0]
        def abc(root):
            if not root:
                return 0
            l=abc(root.left)
            r=abc(root.right)
            r1[0]=max(r1[0],1+l+r)
            return 1+max(l,r)
        abc(root)
        return r1[0]-1
        