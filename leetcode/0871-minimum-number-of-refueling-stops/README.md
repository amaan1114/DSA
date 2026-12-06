# 871. Minimum Number of Refueling Stops

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Dynamic_Programming-blue) ![Topic](https://img.shields.io/badge/Topic-Greedy-blue) ![Topic](https://img.shields.io/badge/Topic-Heap_(Priority_Queue)-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 1 ms |
| Memory | 19.7 MB |
| Submission Date | 2026-12-06T11:51:37.010Z |
| Platform | leetcode |

## Problem Statement

<p>A car travels from a starting position to a destination which is <code>target</code> miles east of the starting position.</p>

<p>There are gas stations along the way. The gas stations are represented as an array <code>stations</code> where <code>stations[i] = [position<sub>i</sub>, fuel<sub>i</sub>]</code> indicates that the <code>i<sup>th</sup></code> gas station is <code>position<sub>i</sub></code> miles east of the starting position and has <code>fuel<sub>i</sub></code> liters of gas.</p>

<p>The car starts with an infinite tank of gas, which initially has <code>startFuel</code> liters of fuel in it. It uses one liter of gas per one mile that it drives. When the car reaches a gas station, it may stop and refuel, transferring all the gas from the station into the car.</p>

<p>Return <em>the minimum number of refueling stops the car must make in order to reach its destination</em>. If it cannot reach the destination, return <code>-1</code>.</p>

<p>Note that if the car reaches a gas station with <code>0</code> fuel left, the car can still refuel there. If the car reaches the destination with <code>0</code> fuel left, it is still considered to have arrived.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<pre>
<strong>Input:</strong> target = 1, startFuel = 1, stations = []
<strong>Output:</strong> 0
<strong>Explanation:</strong> We can reach the target without refueling.
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> target = 100, startFuel = 1, stations = [[10,100]]
<strong>Output:</strong> -1
<strong>Explanation:</strong> We can not reach the target (or even the first gas station).
</pre>

<p>
```

**Example 3:**

```
</p>

<pre>
<strong>Input:</strong> target = 100, startFuel = 10, stations = [[10,60],[20,30],[30,30],[60,40]]
<strong>Output:</strong> 2
<strong>Explanation:</strong> We start with 10 liters of fuel.
We drive to position 10, expending 10 liters of fuel.  We refuel from 0 liters to 60 liters of gas.
Then, we drive from position 10 to position 60 (expending 50 liters of fuel),
and refuel from 10 liters to 50 liters of gas.  We then drive to and reach the target.
We made 2 refueling stops along the way, so we return 2.
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= target, startFuel &lt;= 10<sup>9</sup></code>
- <code>0 &lt;= stations.length &lt;= 500</code>
- <code>1 &lt;= position<sub>i</sub> &lt; position<sub>i+1</sub> &lt; target</code>
- <code>1 &lt;= fuel<sub>i</sub> &lt; 10<sup>9</sup></code>

## Solution

```py
import heapq

class Solution:
    def minRefuelStops(self, target: int, startFuel: int, stations: list[list[int]]) -> int:

        maxHeap = []
        currFuel = startFuel
        currPos = 0
        count = 0

        for pos, fuel in stations + [[target, 0]]:

            # Calculate fuel required to reach this position
            distance = pos - currPos

            currFuel -= distance

            # We cannot reach this position
            while currFuel < 0:

                # No previously visited station available
                if not maxHeap:
                    return -1

                # Refuel from the station with maximum fuel
                currFuel += -heapq.heappop(maxHeap)

                count += 1

            # Store this station's fuel for possible future use
            heapq.heappush(maxHeap, -fuel)

            currPos = pos

        return count
```

[View on LeetCode](https://leetcode.com/problems/minimum-number-of-refueling-stops/)
