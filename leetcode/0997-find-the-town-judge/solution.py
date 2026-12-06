# Runtime: 200 ms
# Memory: 30.5 MB

class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:

        adjMatrix = [[0 for _ in range(n)] for _ in range(n)]

        for i, j in trust:
            adjMatrix[i-1][j-1] = 1

        for i in range(n):

            canAns = True

            for j in range(n):
                if adjMatrix[i][j] == 1:
                    canAns = False
                    break

            if not canAns:
                continue

            for j in range(n):
                if j != i and adjMatrix[j][i] == 0:
                    canAns = False
                    break

            if canAns:
                return i + 1

        return -1