# Runtime: 0 ms
# Memory: 19.3 MB

class Solution:
    def climbStairs(self, n: int) -> int:
        dp={}
        def f(n):
            if(n<0):
                return 0
            if(n==0):
                return 1
            if(n in dp):
                return dp[n]
            step1=f(n-1)
            step2=f(n-2)
            ans = step1+step2
            dp[n] = ans
            return dp[n]
        return f(n)

            
            