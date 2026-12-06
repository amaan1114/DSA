# Runtime: 80 ms
# Memory: 31.2 MB

import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap = []
        for i in nums:
            if(len(heap)<k):
                heapq.heappush(heap,i)
                continue
            if(i<heap[0]):
                continue
            heapq.heappop(heap)
            heapq.heappush(heap,i)
        return heap[0]

                    



    