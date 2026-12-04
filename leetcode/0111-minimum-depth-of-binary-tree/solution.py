# Runtime: 59 ms
# Memory: 44.8 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        min1=[]
        def traverse(root):
            if(root==None):
                return 0
            if(root.left==None):
                return 1+traverse(root.right)
            if(root.right==None):
                return 1+traverse(root.left)
            left = traverse(root.left)
            right = traverse(root.right)
            return 1+min(left,right)
        return traverse(root)


        

            
            


