# Runtime: 3 ms
# Memory: 19.7 MB

class Solution:
    def secondHighest(self, s: str) -> int:
        max1=-1
        max2=-1
        for i in s:
            if(ord(i)>=48 and ord(i)<=57):
                if(int(i)>max1):
                    max2=max1
                    max1=int(i)
                elif(int(i)>max2 and int(i)!=max1):
                    max2=int(i)
        return max2
