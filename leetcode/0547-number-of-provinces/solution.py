# Runtime: 5 ms
# Memory: 20.9 MB

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        adjlist=[[] for _ in range(len(isConnected))]
        for i in range(len(isConnected)):
            for j in range(len(isConnected[i])):
                if(isConnected[i][j]==1 and i!=j):
                    adjlist[i].append(j)
        visited=[0]*len(adjlist)
        def dfs(node):
            visited[node]=1
            for neigh in adjlist[node]:
                if(visited[neigh]==0):
                    dfs(neigh)
        count=0
        for i in range(len(visited)):
            if visited[i]!=1:
                count+=1
                dfs(i)
        return count
        


        
