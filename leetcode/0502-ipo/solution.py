# Runtime: 312 ms
# Memory: 44.9 MB

import heapq
class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:
        projects = sorted(zip(capital, profits))
        max1=0
        heap=[]
        profitgain=0
        i=0
        while k>0:
            while i < len(projects) and projects[i][0] <= w:
                heapq.heappush(heap, -projects[i][1])
                i += 1
            if(len(heap)==0):
                break
            w+=-heapq.heappop(heap)
            k-=1

        return w
        
        
    