# Runtime: 7 ms
# Memory: 20.5 MB

class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        ans = []
        def f(arr,i):
            if(i==len(s)):
                ans.append(''.join(arr))
                return
            if s[i].isalpha():
                arr.append(s[i].upper())
                f(arr, i + 1)
                arr.pop()

                arr.append(s[i].lower())
                f(arr, i + 1)
                arr.pop()

            else:
                arr.append(s[i])
                f(arr, i + 1)
                arr.pop()

        f([],0)
        return ans


            