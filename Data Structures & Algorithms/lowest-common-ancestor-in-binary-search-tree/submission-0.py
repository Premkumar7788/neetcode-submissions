# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        a=p.val
        b=q.val
    
        def abd(root):
            
            if a<= root.val <=b or b<=root.val<=a:
                return root
            if a<root.val>b :
                return abd(root.left)
            if a>root.val<b:
                return abd(root.right)
        return abd(root)