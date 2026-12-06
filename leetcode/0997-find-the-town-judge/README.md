# 997. Find the Town Judge

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-brightgreen) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Hash_Table-blue) ![Topic](https://img.shields.io/badge/Topic-Graph_Theory-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 200 ms |
| Memory | 30.5 MB |
| Submission Date | 2026-12-06T16:40:44.737Z |
| Platform | leetcode |

## Problem Statement

<p>In a town, there are <code>n</code> people labeled from <code>1</code> to <code>n</code>. There is a rumor that one of these people is secretly the town judge.</p>

<p>If the town judge exists, then:</p>

<ol>
	<li>The town judge trusts nobody.</li>
	<li>Everybody (except for the town judge) trusts the town judge.</li>
	<li>There is exactly one person that satisfies properties <strong>1</strong> and <strong>2</strong>.</li>
</ol>

<p>You are given an array <code>trust</code> where <code>trust[i] = [a<sub>i</sub>, b<sub>i</sub>]</code> representing that the person labeled <code>a<sub>i</sub></code> trusts the person labeled <code>b<sub>i</sub></code>. If a trust relationship does not exist in <code>trust</code> array, then such a trust relationship does not exist.</p>

<p>Return <em>the label of the town judge if the town judge exists and can be identified, or return </em><code>-1</code><em> otherwise</em>.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<pre>
<strong>Input:</strong> n = 2, trust = [[1,2]]
<strong>Output:</strong> 2
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> n = 3, trust = [[1,3],[2,3]]
<strong>Output:</strong> 3
</pre>

<p>
```

**Example 3:**

```
</p>

<pre>
<strong>Input:</strong> n = 3, trust = [[1,3],[2,3],[3,1]]
<strong>Output:</strong> -1
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= n &lt;= 1000</code>
- <code>0 &lt;= trust.length &lt;= 10<sup>4</sup></code>
- <code>trust[i].length == 2</code>
- All the pairs of <code>trust</code> are <strong>unique</strong>.
- <code>a<sub>i</sub> != b<sub>i</sub></code>
- <code>1 &lt;= a<sub>i</sub>, b<sub>i</sub> &lt;= n</code>

## Solution

```py
class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:

        adjMatrix = [[0 for _ in range(n)] for _ in range(n)]

        for i, j in trust:
            adjMatrix[i-1][j-1] = 1

        for i in range(n):

            canAns = True

            for j in range(n):
                if adjMatrix[i][j] == 1:
                    canAns = False
                    break

            if not canAns:
                continue

            for j in range(n):
                if j != i and adjMatrix[j][i] == 0:
                    canAns = False
                    break

            if canAns:
                return i + 1

        return -1
```

[View on LeetCode](https://leetcode.com/problems/find-the-town-judge/)
