# 692. Top K Frequent Words

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Hash_Table-blue) ![Topic](https://img.shields.io/badge/Topic-String-blue) ![Topic](https://img.shields.io/badge/Topic-Trie-blue) ![Topic](https://img.shields.io/badge/Topic-Sorting-blue) ![Topic](https://img.shields.io/badge/Topic-Heap_(Priority_Queue)-blue) ![Topic](https://img.shields.io/badge/Topic-Bucket_Sort-blue) ![Topic](https://img.shields.io/badge/Topic-Counting-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 3 ms |
| Memory | 19.5 MB |
| Submission Date | 2026-11-30T09:09:56.472Z |
| Platform | leetcode |

## Problem Statement

<p>Given an array of strings <code>words</code> and an integer <code>k</code>, return <em>the </em><code>k</code><em> most frequent strings</em>.</p>

<p>Return the answer <strong>sorted</strong> by <strong>the frequency</strong> from highest to lowest. Sort the words with the same frequency by their <strong>lexicographical order</strong>.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<pre>
<strong>Input:</strong> words = [&quot;i&quot;,&quot;love&quot;,&quot;leetcode&quot;,&quot;i&quot;,&quot;love&quot;,&quot;coding&quot;], k = 2
<strong>Output:</strong> [&quot;i&quot;,&quot;love&quot;]
<strong>Explanation:</strong> &quot;i&quot; and &quot;love&quot; are the two most frequent words.
Note that &quot;i&quot; comes before &quot;love&quot; due to a lower alphabetical order.
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> words = [&quot;the&quot;,&quot;day&quot;,&quot;is&quot;,&quot;sunny&quot;,&quot;the&quot;,&quot;the&quot;,&quot;the&quot;,&quot;sunny&quot;,&quot;is&quot;,&quot;is&quot;], k = 4
<strong>Output:</strong> [&quot;the&quot;,&quot;is&quot;,&quot;sunny&quot;,&quot;day&quot;]
<strong>Explanation:</strong> &quot;the&quot;, &quot;is&quot;, &quot;sunny&quot; and &quot;day&quot; are the four most frequent words, with the number of occurrence being 4, 3, 2 and 1 respectively.
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= words.length &lt;= 500</code>
- <code>1 &lt;= words[i].length &lt;= 10</code>
- <code>words[i]</code> consists of lowercase English letters.
- <code>k</code> is in the range <code>[1, The number of <strong>unique</strong> words[i]]</code>

## Solution

```py
import heapq
class MaxString:
    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        return self.value > other.value
class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        hashmap = {}
        for i in words:
            if i in hashmap:
                hashmap[i]+=1
            else:
                hashmap[i]=1
        heap=[]
        for i in hashmap:
            heapq.heappush(heap,(hashmap[i],MaxString(i)))
            if(len(heap)>k):
                heapq.heappop(heap)
        ans=[]
        while len(heap)>0:
            ans.append(heapq.heappop(heap)[1].value)
        return ans[::-1]
        

```

[View on LeetCode](https://leetcode.com/problems/top-k-frequent-words/)
