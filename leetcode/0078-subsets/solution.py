# Runtime: 1 ms
# Memory: 19.1 MB

class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans=[]
        def f(i,arr):
            if(i==len(nums)):
                ans.append(arr.copy())
                return
            arr.append(nums[i])
            f(i+1,arr)
            arr.pop()
            f(i+1,arr)
        f(0,[])
        return ans
        
            