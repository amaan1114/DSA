# 767. Reorganize String

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Hash_Table-blue) ![Topic](https://img.shields.io/badge/Topic-String-blue) ![Topic](https://img.shields.io/badge/Topic-Greedy-blue) ![Topic](https://img.shields.io/badge/Topic-Sorting-blue) ![Topic](https://img.shields.io/badge/Topic-Heap_(Priority_Queue)-blue) ![Topic](https://img.shields.io/badge/Topic-Counting-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 2 ms |
| Memory | 19.5 MB |
| Submission Date | 2026-12-04T23:03:19.593Z |
| Platform | leetcode |

## Problem Statement

<p>Given a string <code>s</code>, rearrange the characters of <code>s</code> so that any two adjacent characters are not the same.</p>

<p>Return <em>any possible rearrangement of</em> <code>s</code> <em>or return</em> <code>&quot;&quot;</code> <em>if not possible</em>.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>
<pre><strong>Input:</strong> s = "aab"
<strong>Output:</strong> "aba"
</pre><p>
```

**Example 2:**

```
</p>
<pre><strong>Input:</strong> s = "aaab"
<strong>Output:</strong> ""
</pre>
<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= s.length &lt;= 500</code>
- <code>s</code> consists of lowercase English letters.

## Solution

```py
import heapq
class Solution:
    def reorganizeString(self, s: str) -> str:
        arr=[]
        dict1={}
        for i in s:
            if i in dict1:
                dict1[i]+=1
            else:
                dict1[i]=1
        heap=[]
        for char, freq in dict1.items():
            heapq.heappush(heap, (-freq, char))
        while len(heap)>0:
            p1 = list(heapq.heappop(heap))
            if(len(arr)==0 or arr[-1]!=p1[1]):
                arr.append(p1[1])
                p1[0]+=1

                if(p1[0]!=0):
                    heapq.heappush(heap,(p1[0],p1[1]))
            else:
                if(len(heap)==0):
                    return ""
                p2=list(heapq.heappop(heap))
                arr.append(p2[1])
                p2[0]+=1
                if(p2[0]!=0):
                    heapq.heappush(heap,(p2[0],p2[1]))
                heapq.heappush(heap,(p1[0],p1[1]))
       
        return "".join(arr)

```

[View on LeetCode](https://leetcode.com/problems/reorganize-string/)
