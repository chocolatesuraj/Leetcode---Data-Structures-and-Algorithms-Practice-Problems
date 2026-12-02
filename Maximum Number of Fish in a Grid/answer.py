class Solution:
    def findMaxFish(self, grid: List[List[int]]) -> int:
        m,n=len(grid),len(grid[0])

        vis=[[0]*n for i in range(m)]

        def dfs(i,j):
            fish=0
            stack=[(i,j)]
            while stack:
                x,y=stack.pop()
                if vis[x][y]==True:
                    continue 
                fish+=grid[x][y]
                vis[x][y]=True
                if x+1<m and vis[x+1][y]==0 and grid[x+1][y]!=0:
                    stack.append((x+1,y))
                
                if y+1<n and vis[x][y+1]==0 and grid[x][y+1]!=0:
                    stack.append((x,y+1))

                if x-1>=0 and vis[x-1][y]==0 and  grid[x-1][y]!=0:
                    stack.append((x-1,y))
                
                if y-1>=0 and vis[x][y-1]==0 and grid[x][y-1]!=0:
                    stack.append((x,y-1))
            return fish 

        maxfish=0
        for i in range(0,m):
            for j in range(0,n):
                if grid[i][j]!=0 and vis[i][j]==0:
                    maxfish=max(maxfish,dfs(i,j))
        return maxfish 

                
                
