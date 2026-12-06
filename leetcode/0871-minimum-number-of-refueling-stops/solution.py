# Runtime: 1 ms
# Memory: 19.7 MB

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