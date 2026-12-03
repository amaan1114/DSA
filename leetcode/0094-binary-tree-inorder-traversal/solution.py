# Runtime: 0 ms
# Memory: 19 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        arr=[]
        def travserse(root):
            if(root==None):
                return
            travserse(root.left)
            arr.append(root.val)
            travserse(root.right)
        travserse(root)
        return arr

