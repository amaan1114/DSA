# 131. Palindrome Partitioning

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-String-blue) ![Topic](https://img.shields.io/badge/Topic-Dynamic_Programming-blue) ![Topic](https://img.shields.io/badge/Topic-Backtracking-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 47 ms |
| Memory | 33.3 MB |
| Submission Date | 2026-12-02T08:01:00.055Z |
| Platform | leetcode |

## Problem Statement

<p>Given a string <code>s</code>, partition <code>s</code> such that every <span data-keyword="substring-nonempty">substring</span> of the partition is a <span data-keyword="palindrome-string"><strong>palindrome</strong></span>. Return <em>all possible palindrome partitioning of </em><code>s</code>.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>
<pre><strong>Input:</strong> s = "aab"
<strong>Output:</strong> [["a","a","b"],["aa","b"]]
</pre><p>
```

**Example 2:**

```
</p>
<pre><strong>Input:</strong> s = "a"
<strong>Output:</strong> [["a"]]
</pre>
<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= s.length &lt;= 16</code>
- <code>s</code> contains only lowercase English letters.

## Solution

```py
class Solution:
    def partition(self, s: str) -> list[list[str]]:
        def isPalindrom(s):
            left=0
            right=len(s)-1
            while left<=right:
                if(s[left]!=s[right]):
                    return False
                left+=1
                right-=1
                    
            return True
        ans=[]
        def backtrack(i,arr):
            if(i==len(s)):
                ans.append(arr.copy())
                return
            for j in range(i,len(s)):
                substring = s[i:j+1]
                if isPalindrom(substring):
                    arr.append(substring)
                    backtrack(j+1, arr)
                    arr.pop()
        backtrack(0,[])
        return ans
       



```

[View on LeetCode](https://leetcode.com/problems/palindrome-partitioning/)
