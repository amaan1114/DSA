# Runtime: 0 ms
# Memory: 19.2 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        def traverse(root1,root2):
            if(root1==None and root2==None):
                return True
            if(root1==None or root2==None):
                return False
            if(root1.val!=root2.val):
                return False
            l = traverse(root1.left,root2.left)
            r = traverse(root1.right,root2.right)
            return l and r
        return traverse(p,q)
