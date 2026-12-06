# Runtime: 47 ms
# Memory: 19.3 MB

class Solution:
    def fib(self, n: int) -> int:
        dp={}
        def f(n):
            if(n==0):
                return 0
            if(n==1):
                return 1
            if(n in dp):
                return dp[n]
            a1 = f(n-1)
            a2 = f(n-2)
            ans = a1+a2
            dp[n] = ans
            return dp[n]
        return f(n)