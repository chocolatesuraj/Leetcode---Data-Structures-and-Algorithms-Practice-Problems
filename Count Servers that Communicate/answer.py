class Solution:
    def countServers(self, grid: list[list[int]]) -> int:
        m,n=len(grid),len(grid[0])
        store=defaultdict(set)
        ans=set()
        rowcount=[0]*m
        colcount=[0]*n
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1:
                    rowcount[i]+=1
                    colcount[j]+=1
        ans=0
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1: 
                    if rowcount[i]>=2 or colcount[j]>=2:
                        ans+=1

        return ans

                    
