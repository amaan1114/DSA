# Runtime: 0 ms
# Memory: 19.3 MB

import heapq
class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        heap=[]
        if(len(stones)==1):
            return stones[0]
        for i in stones:
            heapq.heappush(heap,-i)
        while len(heap)>1:
            f = -heapq.heappop(heap)
            s = -heapq.heappop(heap)
            difference = f-s
            if(difference!=0):
                heapq.heappush(heap,-difference)

        if(len(heap)==0):
            return 0
        return -int(''.join(map(str, heap)))
            
                
