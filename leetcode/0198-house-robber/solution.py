# Runtime: 1162 ms
# Memory: 244.2 MB

class Solution:
    def rob(self, nums: list[int]) -> int:
        dp = {}
        def f(i,money):
            if(i>=len(nums)):
                return money
            if((i,money) in dp):
                return dp[(i,money)]
            rob = f(i+2,money+nums[i])
            notrob = f(i+1,money)
            dp[(i,money)]=max(rob,notrob)
            return dp[(i,money)]
        return f(0,0)
