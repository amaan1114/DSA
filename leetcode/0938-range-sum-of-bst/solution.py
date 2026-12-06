# Runtime: 25 ms
# Memory: 28.1 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        arr=[]
        sum1=0
        def traverse(root):
            if(root == None):
                return
            traverse(root.left)
            arr.append(root.val)
            traverse(root.right)
        traverse(root)
        for i in arr:
            if low<=i<=high:
                sum1+=i
        return sum1
            