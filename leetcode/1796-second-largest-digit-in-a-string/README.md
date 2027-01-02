# 1796. Second Largest Digit in a String

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-brightgreen) ![Topic](https://img.shields.io/badge/Topic-Hash_Table-blue) ![Topic](https://img.shields.io/badge/Topic-String-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 5 ms |
| Memory | 19.4 MB |
| Submission Date | 2027-01-02T05:20:59.048Z |
| Platform | leetcode |

## Problem Statement

<p>Given an alphanumeric string <code>s</code>, return <em>the <strong>second largest</strong> numerical digit that appears in </em><code>s</code><em>, or </em><code>-1</code><em> if it does not exist</em>.</p>

<p>An <strong>alphanumeric</strong><strong> </strong>string is a string consisting of lowercase English letters and digits.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<pre>
<strong>Input:</strong> s = &quot;dfa12321afd&quot;
<strong>Output:</strong> 2
<strong>Explanation:</strong> The digits that appear in s are [1, 2, 3]. The second largest digit is 2.
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> s = &quot;abc1111&quot;
<strong>Output:</strong> -1
<strong>Explanation:</strong> The digits that appear in s are [1]. There is no second largest digit. 
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= s.length &lt;= 500</code>
- <code>s</code> consists of only lowercase English letters and digits.

## Solution

```py
class Solution:
    def secondHighest(self, s: str) -> int:
        max1=-1
        max2=-1
        for i in s:
            if(ord(i)>=48 and ord(i)<=57):
                if(int(i)>max1):
                    max2=max1
                    max1=int(i)
                elif(int(i)>max2 and int(i)!=max1):
                    max2=int(i)
        return max2

```

[View on LeetCode](https://leetcode.com/problems/second-largest-digit-in-a-string/)
