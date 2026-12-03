# Runtime: 0 ms
# Memory: 19.1 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        ans = [] 
        def traverse(root):
            if(root==None):
                return
            ans.append(root.val)
            traverse(root.left)
            traverse(root.right)
        traverse(root)
        return ans 