# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def abc(root,value):
            if not root:
                return 0
            res= 1 if root.val>=value else 0
            value= max(value,root.val)
            res+=abc(root.left,value)
            res+=abc(root.right,value)

            return res
        return abc(root,root.val)