class Solution:
    def countServers(self, grid: list[list[int]]) -> int:
        m,n=len(grid),len(grid[0])
        store=defaultdict(set)
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1:
                    store["i"+str(i)].add(str(i)+" "+str(j))
                    store["j"+str(j)].add(str(i)+" "+str(j))
        ans=set()
        for key,val in store.items():
            if len(val)>=2:
                ans= ans | val
        return len(ans)
