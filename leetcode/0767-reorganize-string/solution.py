# Runtime: 2 ms
# Memory: 19.5 MB

import heapq
class Solution:
    def reorganizeString(self, s: str) -> str:
        arr=[]
        dict1={}
        for i in s:
            if i in dict1:
                dict1[i]+=1
            else:
                dict1[i]=1
        heap=[]
        for char, freq in dict1.items():
            heapq.heappush(heap, (-freq, char))
        while len(heap)>0:
            p1 = list(heapq.heappop(heap))
            if(len(arr)==0 or arr[-1]!=p1[1]):
                arr.append(p1[1])
                p1[0]+=1

                if(p1[0]!=0):
                    heapq.heappush(heap,(p1[0],p1[1]))
            else:
                if(len(heap)==0):
                    return ""
                p2=list(heapq.heappop(heap))
                arr.append(p2[1])
                p2[0]+=1
                if(p2[0]!=0):
                    heapq.heappush(heap,(p2[0],p2[1]))
                heapq.heappush(heap,(p1[0],p1[1]))
       
        return "".join(arr)
