# 130. Surrounded Regions

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Depth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Breadth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Union--Find-blue) ![Topic](https://img.shields.io/badge/Topic-Matrix-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 43 ms |
| Memory | 31.7 MB |
| Submission Date | 2026-12-30T07:48:22.294Z |
| Platform | leetcode |

## Problem Statement

<p>You are given an <code>m x n</code> matrix <code>board</code> containing <strong>letters</strong> <code>&#39;X&#39;</code> and <code>&#39;O&#39;</code>, <strong>capture regions</strong> that are <strong>surrounded</strong>:</p>

<ul>
	<li><strong>Connect</strong>: A cell is connected to adjacent cells horizontally or vertically.</li>
	<li><strong>Region</strong>: To form a region <strong>connect every</strong> <code>&#39;O&#39;</code> cell.</li>
	<li><strong>Surround</strong>: A region is surrounded if none of the <code>&#39;O&#39;</code> cells in that region are on the edge of the board. Such regions are <strong>completely enclosed </strong>by <code>&#39;X&#39;</code> cells.</li>
</ul>

<p>To capture a <strong>surrounded region</strong>, replace all <code>&#39;O&#39;</code>s with <code>&#39;X&#39;</code>s <strong>in-place</strong> within the original board. You do not need to return anything.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">board = [[&quot;X&quot;,&quot;X&quot;,&quot;X&quot;,&quot;X&quot;],[&quot;X&quot;,&quot;O&quot;,&quot;O&quot;,&quot;X&quot;],[&quot;X&quot;,&quot;X&quot;,&quot;O&quot;,&quot;X&quot;],[&quot;X&quot;,&quot;O&quot;,&quot;X&quot;,&quot;X&quot;]]</span></p>

<p><strong>Output:</strong> <span class="example-io">[[&quot;X&quot;,&quot;X&quot;,&quot;X&quot;,&quot;X&quot;],[&quot;X&quot;,&quot;X&quot;,&quot;X&quot;,&quot;X&quot;],[&quot;X&quot;,&quot;X&quot;,&quot;X&quot;,&quot;X&quot;],[&quot;X&quot;,&quot;O&quot;,&quot;X&quot;,&quot;X&quot;]]</span></p>

<p><strong>Explanation:</strong></p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/02/19/xogrid.jpg" style="width: 367px; height: 158px;" />
<p>In the above diagram, the bottom region is not captured because it is on the edge of the board and cannot be surrounded.</p>
</div>

<p>
```

**Example 2:**

```
</p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">board = [[&quot;X&quot;]]</span></p>

<p><strong>Output:</strong> <span class="example-io">[[&quot;X&quot;]]</span></p>
</div>

<p>&nbsp;</p>
```

## Constraints

- <code>m == board.length</code>
- <code>n == board[i].length</code>
- <code>1 &lt;= m, n &lt;= 200</code>
- <code>board[i][j]</code> is <code>&#39;X&#39;</code> or <code>&#39;O&#39;</code>.

## Solution

```py

from collections import deque

class Solution:

    def solve(self, board: list[list[str]]) -> None:

        if not board or not board[0]:
            return

        def checkCorrect(change):
            for i, j in change:
                if (i == 0 or j == 0 or
                    i == len(board) - 1 or
                    j == len(board[0]) - 1):
                    return False
            return True

        visited = set()

        for i in range(len(board)):
            for j in range(len(board[0])):

                if board[i][j] == 'O' and (i, j) not in visited:

                    change = set()
                    dq = deque([(i, j)])
                    visited.add((i, j))

                    while dq:

                        x, y = dq.popleft()
                        change.add((x, y))

                        # Down
                        if x + 1 < len(board) and board[x+1][y] == 'O':
                            if (x+1, y) not in visited:
                                visited.add((x+1, y))
                                dq.append((x+1, y))

                        # Up
                        if x - 1 >= 0 and board[x-1][y] == 'O':
                            if (x-1, y) not in visited:
                                visited.add((x-1, y))
                                dq.append((x-1, y))

                        # Right
                        if y + 1 < len(board[0]) and board[x][y+1] == 'O':
                            if (x, y+1) not in visited:
                                visited.add((x, y+1))
                                dq.append((x, y+1))

                        # Left
                        if y - 1 >= 0 and board[x][y-1] == 'O':
                            if (x, y-1) not in visited:
                                visited.add((x, y-1))
                                dq.append((x, y-1))

                    if checkCorrect(change):
                        for x, y in change:
                            board[x][y] = 'X'

```

[View on LeetCode](https://leetcode.com/problems/surrounded-regions/)
