# Runtime: 1 ms
# Memory: 22.2 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        if(root==None):
            return None 
        if(root.val<key):
            root.right = self.deleteNode(root.right,key)
        elif(root.val>key):
            root.left = self.deleteNode(root.left,key)
        else:
            if(root.left==None):
                return root.right
            elif(root.right==None):
                return root.left
            else:
                pred = root.left
                while pred.right:
                    pred=pred.right
                root.val = pred.val
                root.left = self.deleteNode(root.left,pred.val)
        return root
        