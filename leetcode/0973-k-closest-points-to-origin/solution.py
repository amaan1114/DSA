# Runtime: 94 ms
# Memory: 24.7 MB

import heapq
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        heap = []
        for i in points:
            dist = (i[0]**2)+(i[1]**2)
            if(len(heap)<k):
                heapq.heappush(heap,(-dist,i))
                continue
            if(dist>-heap[0][0]):
                continue
            heapq.heappop(heap)
            heapq.heappush(heap,(-dist,i))
        print(heap)
        ans=[]
        while len(heap)>0:
            ans.append(heapq.heappop(heap)[1])
        return ans
        