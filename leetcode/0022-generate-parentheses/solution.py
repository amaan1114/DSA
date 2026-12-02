# Runtime: 89 ms
# Memory: 19.3 MB

class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        def checkParenthesis(arr):
            stack = []
            for i in arr:
                if(len(stack)!=0 and (i==')' and stack[-1]=='(')):
                    stack.pop()
                    continue
                stack.append(i)
            if(len(stack)==0):
                return True
            else:
                return False
        ans=[]
        s='()'

        def back(arr,string):
            if(len(arr)==n*2):
                if(checkParenthesis(arr)):
                    ans.append("".join(arr))
                return
            for i in string:
                arr.append(i)
                back(arr,string)
                arr.pop()
        back([],s)

        return ans

                
                

