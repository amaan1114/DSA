# Runtime: 47 ms
# Memory: 33.3 MB

class Solution:
    def partition(self, s: str) -> list[list[str]]:
        def isPalindrom(s):
            left=0
            right=len(s)-1
            while left<=right:
                if(s[left]!=s[right]):
                    return False
                left+=1
                right-=1
                    
            return True
        ans=[]
        def backtrack(i,arr):
            if(i==len(s)):
                ans.append(arr.copy())
                return
            for j in range(i,len(s)):
                substring = s[i:j+1]
                if isPalindrom(substring):
                    arr.append(substring)
                    backtrack(j+1, arr)
                    arr.pop()
        backtrack(0,[])
        return ans
       


