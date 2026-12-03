# Runtime: 36 ms
# Memory: 23 MB

import heapq
class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        heap=[]
        for i in matrix:
            for j in i:
                heapq.heappush(heap,j)
        ans=[]
        while len(heap)>0:
            ans.append(heapq.heappop(heap))
        return ans[k-1]
    
            