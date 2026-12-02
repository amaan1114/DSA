# Runtime: 0 ms
# Memory: 19.9 MB

import heapq
class greater:
    def __init__(self,value):
        self.value = value
    def __lt__(self,other):
        return other.value<self.value
class Solution:
    def kWeakestRows(self, mat: list[list[int]], k: int) -> list[int]:
        heap = []
        for i in range(len(mat)):
            heapq.heappush(heap,(-sum(mat[i]),greater(i)))
            if(len(heap)>k):
                heapq.heappop(heap)
                continue
            
        ans = []
        while len(heap)!=0:
            ans.append(heapq.heappop(heap)[1].value)
        return ans[::-1]

