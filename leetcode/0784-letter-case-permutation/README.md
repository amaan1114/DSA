# 784. Letter Case Permutation

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-String-blue) ![Topic](https://img.shields.io/badge/Topic-Backtracking-blue) ![Topic](https://img.shields.io/badge/Topic-Bit_Manipulation-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 7 ms |
| Memory | 20.5 MB |
| Submission Date | 2026-12-07T06:41:42.301Z |
| Platform | leetcode |

## Problem Statement

<p>Given a string <code>s</code>, you&nbsp;can transform every letter individually to be lowercase or uppercase to create another string.</p>

<p>Return <em>a list of all possible strings we could create</em>. Return the output in <strong>any order</strong>.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<pre>
<strong>Input:</strong> s = &quot;a1b2&quot;
<strong>Output:</strong> [&quot;a1b2&quot;,&quot;a1B2&quot;,&quot;A1b2&quot;,&quot;A1B2&quot;]
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> s = &quot;3z4&quot;
<strong>Output:</strong> [&quot;3z4&quot;,&quot;3Z4&quot;]
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= s.length &lt;= 12</code>
- <code>s</code> consists of lowercase English letters, uppercase English letters, and digits.

## Solution

```py
class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        ans = []
        def f(arr,i):
            if(i==len(s)):
                ans.append(''.join(arr))
                return
            if s[i].isalpha():
                arr.append(s[i].upper())
                f(arr, i + 1)
                arr.pop()

                arr.append(s[i].lower())
                f(arr, i + 1)
                arr.pop()

            else:
                arr.append(s[i])
                f(arr, i + 1)
                arr.pop()

        f([],0)
        return ans


            
```

[View on LeetCode](https://leetcode.com/problems/letter-case-permutation/)
