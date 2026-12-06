# Runtime: 0 ms
# Memory: 19.2 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        ans=[]
        def traverse(str1,root):
            if(root==None):
                str1.append('None')
                return 
            if(root.left==None and root.right==None):
                str1.append(str(root.val))
                ans.append("->".join(str1))
                return
            str1.append(str(root.val))
            traverse(str1,root.left)
            str1.pop()
            traverse(str1,root.right)
            str1.pop()
            
        traverse([],root)
        return ans
            

            


