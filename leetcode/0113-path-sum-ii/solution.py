# Runtime: 2 ms
# Memory: 20.1 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        ans=[]
        if(root==None):
            return ans
        def traverse(node, arr, currSum):
            if node is None:
                return

            arr.append(node.val)
            currSum += node.val

            if node.left is None and node.right is None:
                if currSum == targetSum:
                    ans.append(arr.copy())
            else:
                traverse(node.left, arr, currSum)
                traverse(node.right, arr, currSum)

            arr.pop()
        traverse(root,[],0)
        return ans