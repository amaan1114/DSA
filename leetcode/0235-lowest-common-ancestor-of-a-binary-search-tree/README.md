# 235. Lowest Common Ancestor of a Binary Search Tree

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Tree-blue) ![Topic](https://img.shields.io/badge/Topic-Depth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Binary_Search_Tree-blue) ![Topic](https://img.shields.io/badge/Topic-Binary_Tree-blue) ![Topic](https://img.shields.io/badge/Topic-Binary_Lifting-blue) ![Topic](https://img.shields.io/badge/Topic-Lowest_Common_Ancestor-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 70 ms |
| Memory | 22.5 MB |
| Submission Date | 2026-12-08T16:59:23.777Z |
| Platform | leetcode |

## Problem Statement

<p>Given a binary search tree (BST), find the lowest common ancestor (LCA) node of two given nodes in the BST.</p>

<p>According to the <a href="https://en.wikipedia.org/wiki/Lowest_common_ancestor" target="_blank">definition of LCA on Wikipedia</a>: &ldquo;The lowest common ancestor is defined between two nodes <code>p</code> and <code>q</code> as the lowest node in <code>T</code> that has both <code>p</code> and <code>q</code> as descendants (where we allow <strong>a node to be a descendant of itself</strong>).&rdquo;</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>
<img alt="" src="https://assets.leetcode.com/uploads/2018/12/14/binarysearchtree_improved.png" style="width: 200px; height: 190px;" />
<pre>
<strong>Input:</strong> root = [6,2,8,0,4,7,9,null,null,3,5], p = 2, q = 8
<strong>Output:</strong> 6
<strong>Explanation:</strong> The LCA of nodes 2 and 8 is 6.
</pre>

<p>
```

**Example 2:**

```
</p>
<img alt="" src="https://assets.leetcode.com/uploads/2018/12/14/binarysearchtree_improved.png" style="width: 200px; height: 190px;" />
<pre>
<strong>Input:</strong> root = [6,2,8,0,4,7,9,null,null,3,5], p = 2, q = 4
<strong>Output:</strong> 2
<strong>Explanation:</strong> The LCA of nodes 2 and 4 is 2, since a node can be a descendant of itself according to the LCA definition.
</pre>

<p>
```

**Example 3:**

```
</p>

<pre>
<strong>Input:</strong> root = [2,1], p = 2, q = 1
<strong>Output:</strong> 2
</pre>

<p>&nbsp;</p>
```

## Constraints

- The number of nodes in the tree is in the range <code>[2, 10<sup>5</sup>]</code>.
- <code>-10<sup>9</sup> &lt;= Node.val &lt;= 10<sup>9</sup></code>
- All <code>Node.val</code> are <strong>unique</strong>.
- <code>p != q</code>
- <code>p</code> and <code>q</code> will exist in the BST.

## Solution

```py
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        found1=[False]
        found2 = [False]
        def traverse(root,p,q):
            if(root==None):
                return
            if(root==p):
                found1[0]=True
            if(root==q):
                found2[0]=True
            traverse(root.left,p,q)
            traverse(root.right,p,q)
        def CA(root):
            if(root.val>p.val and root.val>q.val):
                return CA(root.left)
            elif(root.val<p.val and root.val<q.val):
                return CA(root.right)
            else:
                return root
        traverse(root,p,q)
        if(found1[0] and found2[0]):
            return CA(root)
        return -1
                       
```

[View on LeetCode](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/)
