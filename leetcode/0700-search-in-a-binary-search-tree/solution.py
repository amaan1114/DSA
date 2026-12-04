# Runtime: 0 ms
# Memory: 21 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        arr=[None]
        def traverse(root):
            if(root==None):
                return
            if(val==root.val):
                arr[0]=root
            if(val<root.val):
                traverse(root.left)
            else:
                traverse(root.right)
        traverse(root)
        return arr[0]
