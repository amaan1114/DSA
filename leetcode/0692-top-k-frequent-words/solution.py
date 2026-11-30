# Runtime: 3 ms
# Memory: 19.5 MB

import heapq
class MaxString:
    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        return self.value > other.value
class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        hashmap = {}
        for i in words:
            if i in hashmap:
                hashmap[i]+=1
            else:
                hashmap[i]=1
        heap=[]
        for i in hashmap:
            heapq.heappush(heap,(hashmap[i],MaxString(i)))
            if(len(heap)>k):
                heapq.heappop(heap)
        ans=[]
        while len(heap)>0:
            ans.append(heapq.heappop(heap)[1].value)
        return ans[::-1]
        
