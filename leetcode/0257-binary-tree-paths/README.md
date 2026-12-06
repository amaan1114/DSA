# 257. Binary Tree Paths

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-brightgreen) ![Topic](https://img.shields.io/badge/Topic-String-blue) ![Topic](https://img.shields.io/badge/Topic-Backtracking-blue) ![Topic](https://img.shields.io/badge/Topic-Tree-blue) ![Topic](https://img.shields.io/badge/Topic-Depth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Binary_Tree-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 0 ms |
| Memory | 19.2 MB |
| Submission Date | 2026-12-06T15:55:31.657Z |
| Platform | leetcode |

## Problem Statement

<p>You are given the <code>root</code> of a binary tree.</p>

<p>Return all <strong>root-to-leaf</strong> paths<em> </em>in <strong>any order</strong>.</p>

<p>A <strong>leaf</strong> is a node with no children.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/03/12/paths-tree.jpg" style="width: 207px; height: 293px;" />
<pre>
<strong>Input:</strong> root = [1,2,3,null,5]
<strong>Output:</strong> [&quot;1-&gt;2-&gt;5&quot;,&quot;1-&gt;3&quot;]
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> root = [1]
<strong>Output:</strong> [&quot;1&quot;]
</pre>

<p>&nbsp;</p>
```

## Constraints

- The number of nodes in the tree is in the range <code>[1, 100]</code>.
- <code>-100 &lt;= Node.val &lt;= 100</code>

## Solution

```py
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
            

            



```

[View on LeetCode](https://leetcode.com/problems/binary-tree-paths/)
