# Runtime: 1 ms
# Memory: 19.1 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        def traverse(root):
            if root==None:
                return
            root.left,root.right=root.right,root.left
            traverse(root.left)
            traverse(root.right)
        traverse(root)
        return root

