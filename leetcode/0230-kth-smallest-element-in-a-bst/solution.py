# Runtime: 1 ms
# Memory: 22.3 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left

class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        arr=[]
        def traversal(root):
            if root==None:
                return 
            traversal(root.left)
            arr.append(root.val)
            traversal(root.right)
        traversal(root)
        return arr[k-1]
    
