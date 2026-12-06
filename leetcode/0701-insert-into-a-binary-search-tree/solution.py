# Runtime: 2 ms
# Memory: 21.2 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        def traverse(root):
            if(root==None):
                return
            if(root.val>val):
                if(root.left==None):
                    root.left=TreeNode(val)
                    return
                else:
                    traverse(root.left)
            elif(root.val<val):
                if(root.right==None):
                    root.right = TreeNode(val)
                    return
                else:
                    traverse(root.right)            
        traverse(root)
        if(root==None):
            return TreeNode(val)
        return root
