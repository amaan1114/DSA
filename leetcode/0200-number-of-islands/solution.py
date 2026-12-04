# Runtime: 287 ms
# Memory: 22.7 MB

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def valid(i,j,n,m):
            if((i<0 or i>=n) or (j<0 or j>=m)):
                return False
            return True
        visited = [[0 for _ in range(len(grid[0]))] for _ in range(len(grid))]
        print(visited)
        x=[1,-1,0,0]
        y=[0,0,1,-1]
        def dfs(i,j,n,m):
            print(i,j)
            visited[i][j]=1
            for k in range(4):
                row = i+x[k]
                col = j+y[k]
                if(valid(row,col,n,m) and grid[row][col]=='1' and visited[row][col]==0):
                    dfs(row,col,n,m)
        n=len(grid)
        m=len(grid[0])
        res=0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if(grid[i][j]=='1' and visited[i][j]==0):
                    dfs(i,j,n,m)
                    res+=1
        return res
        


