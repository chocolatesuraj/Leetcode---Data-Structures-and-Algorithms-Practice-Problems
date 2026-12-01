class Solution:
    def findChampion(self, n: int, edges: List[List[int]]) -> int:
        ind=[0]*n
        for edge in edges:
            ind[edge[1]]+=1
        zeroind=0

        for node in range(0,n):
            if ind[node]==0:
                znode=node
                zeroind+=1

        if zeroind>1:
            return -1
        else:
            return znode
            

       


                

            
