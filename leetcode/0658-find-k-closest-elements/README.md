# 658. Find K Closest Elements

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Two_Pointers-blue) ![Topic](https://img.shields.io/badge/Topic-Binary_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Sliding_Window-blue) ![Topic](https://img.shields.io/badge/Topic-Sorting-blue) ![Topic](https://img.shields.io/badge/Topic-Heap_(Priority_Queue)-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 169 ms |
| Memory | 22.1 MB |
| Submission Date | 2026-12-01T05:30:02.113Z |
| Platform | leetcode |

## Problem Statement

<p>Given a <strong>sorted</strong> integer array <code>arr</code>, two integers <code>k</code> and <code>x</code>, return the <code>k</code> closest integers to <code>x</code> in the array. The result should also be sorted in ascending order.</p>

<p>An integer <code>a</code> is closer to <code>x</code> than an integer <code>b</code> if:</p>

<ul>
	<li><code>|a - x| &lt; |b - x|</code>, or</li>
	<li><code>|a - x| == |b - x|</code> and <code>a &lt; b</code></li>
</ul>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">arr = [1,2,3,4,5], k = 4, x = 3</span></p>

<p><strong>Output:</strong> <span class="example-io">[1,2,3,4]</span></p>
</div>

<p>
```

**Example 2:**

```
</p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">arr = [1,1,2,3,4,5], k = 4, x = -1</span></p>

<p><strong>Output:</strong> <span class="example-io">[1,1,2,3]</span></p>
</div>

<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= k &lt;= arr.length</code>
- <code>1 &lt;= arr.length &lt;= 10<sup>4</sup></code>
- <code>arr</code> is sorted in <strong>ascending</strong> order.
- <code>-10<sup>4</sup> &lt;= arr[i], x &lt;= 10<sup>4</sup></code>

## Solution

```py
import heapq
class greater:
    def __init__(self,value):
        self.value = value
    def __lt__(self,other):
        return self.value>other.value
class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        heap=[]
        for i in arr:
            distance = abs(x-i)
            heapq.heappush(heap,(-distance,greater(i)))
            if(len(heap)>k):
                heapq.heappop(heap)      
        ans=[]
        while len(heap)>0:
            ans.append(heapq.heappop(heap)[1].value)
        return sorted(ans)



```

[View on LeetCode](https://leetcode.com/problems/find-k-closest-elements/)
