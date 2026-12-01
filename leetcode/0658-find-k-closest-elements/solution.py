# Runtime: 169 ms
# Memory: 22.1 MB

import heapq
class greater:
    def __init__(self,value):
        self.value = value
    def __lt__(self,other):
        return self.value>other.value
class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        heap=[]
        for i in arr:
            distance = abs(x-i)
            heapq.heappush(heap,(-distance,greater(i)))
            if(len(heap)>k):
                heapq.heappop(heap)      
        ans=[]
        while len(heap)>0:
            ans.append(heapq.heappop(heap)[1].value)
        return sorted(ans)


