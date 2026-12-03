# Runtime: 0 ms
# Memory: 19.6 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrderBottom(self, root: TreeNode | None) -> list[list[int]]:
        dict1={}
        def traverse(level,root):
            if root==None:
                return 
            if(level in dict1):
                dict1[level].append(root.val)
            else:
                dict1[level]=[root.val]
            traverse(level+1,root.left)
            traverse(level+1,root.right)
        traverse(0,root)
        ans=[]
        for i in dict1:
            ans.append(dict1[i])
        return ans[::-1]      

        
