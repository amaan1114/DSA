# Runtime: 14 ms
# Memory: 23.9 MB

import heapq
class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        heap=[]
        for i in matrix:
            for j in i:
                if(len(heap)<k):
                    heapq.heappush(heap,-j)
                    continue
                if(-heap[0]<=j):
                    continue
                heapq.heappop(heap)
                heapq.heappush(heap,-j)

        return -heap[0]
    
    
            