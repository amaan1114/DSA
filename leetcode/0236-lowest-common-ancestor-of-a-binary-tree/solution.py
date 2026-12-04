# Runtime: 141 ms
# Memory: 51.6 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        ans=[None]
        def traverse(root):
            if root==None:
                return 0
            left = traverse(root.left)
            right = traverse(root.right)
            self1=0
            if(root==p or root==q):
                self1=1
            total=left+right+self1
            if(total==2 and ans[0]==None):
                ans[0]=root
            return total
        traverse(root)
        return ans[0]


            
            
            
            
            
