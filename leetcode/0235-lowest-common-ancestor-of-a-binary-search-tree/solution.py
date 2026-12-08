# Runtime: 70 ms
# Memory: 22.5 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        found1=[False]
        found2 = [False]
        def traverse(root,p,q):
            if(root==None):
                return
            if(root==p):
                found1[0]=True
            if(root==q):
                found2[0]=True
            traverse(root.left,p,q)
            traverse(root.right,p,q)
        def CA(root):
            if(root.val>p.val and root.val>q.val):
                return CA(root.left)
            elif(root.val<p.val and root.val<q.val):
                return CA(root.right)
            else:
                return root
        traverse(root,p,q)
        if(found1[0] and found2[0]):
            return CA(root)
        return -1
                       