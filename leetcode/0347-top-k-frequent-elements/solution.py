# Runtime: 5 ms
# Memory: 22.8 MB

import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        hashmap = {}
        for i in nums:
            if(i in hashmap):
                hashmap[i]+=1
            else:
                hashmap[i]=1
        heap=[]
        for i in hashmap:
            if(len(heap)<k):
                heapq.heappush(heap,(hashmap[i],i))
                continue
            if(hashmap[i]<heap[0][0]):
                continue
            heapq.heappop(heap)
            heapq.heappush(heap,(hashmap[i],i))
        ans=[]
        while len(heap)>0:
            ele = heapq.heappop(heap)
            ans.append(ele[1])
        return ans




