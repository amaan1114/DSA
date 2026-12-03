# 378. Kth Smallest Element in a Sorted Matrix

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Binary_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Sorting-blue) ![Topic](https://img.shields.io/badge/Topic-Heap_(Priority_Queue)-blue) ![Topic](https://img.shields.io/badge/Topic-Matrix-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 14 ms |
| Memory | 23.9 MB |
| Submission Date | 2026-12-03T08:57:49.398Z |
| Platform | leetcode |

## Problem Statement

<p>Given an <code>n x n</code> <code>matrix</code> where each of the rows and columns is sorted in ascending order, return <em>the</em> <code>k<sup>th</sup></code> <em>smallest element in the matrix</em>.</p>

<p>Note that it is the <code>k<sup>th</sup></code> smallest element <strong>in the sorted order</strong>, not the <code>k<sup>th</sup></code> <strong>distinct</strong> element.</p>

<p>You must find a solution with a memory complexity better than <code>O(n<sup>2</sup>)</code>.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<pre>
<strong>Input:</strong> matrix = [[1,5,9],[10,11,13],[12,13,15]], k = 8
<strong>Output:</strong> 13
<strong>Explanation:</strong> The elements in the matrix are [1,5,9,10,11,12,13,<u><strong>13</strong></u>,15], and the 8<sup>th</sup> smallest number is 13
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> matrix = [[-5]], k = 1
<strong>Output:</strong> -5
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>n == matrix.length == matrix[i].length</code>
- <code>1 &lt;= n &lt;= 300</code>
- <code>-10<sup>9</sup> &lt;= matrix[i][j] &lt;= 10<sup>9</sup></code>
- All the rows and columns of <code>matrix</code> are <strong>guaranteed</strong> to be sorted in <strong>non-decreasing order</strong>.
- <code>1 &lt;= k &lt;= n<sup>2</sup></code>

## Solution

```py
import heapq
class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        heap=[]
        for i in matrix:
            for j in i:
                if(len(heap)<k):
                    heapq.heappush(heap,-j)
                    continue
                if(-heap[0]<=j):
                    continue
                heapq.heappop(heap)
                heapq.heappush(heap,-j)

        return -heap[0]
    
    
            
```

[View on LeetCode](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/)
