class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        n=len(graph)
        visited=[-1]*n
        def dfs(node,t):
            ans=True
            if visited[node]==-1:
                visited[node]=t
                for adj in graph[node]:
                    if t==0:
                        ans= ans and dfs(adj,1)
                    else:
                        ans= ans and dfs(adj,0)
                    if ans==False:
                        return ans
                return ans

            elif visited[node]!=-1 and visited[node]!=t:
                return False
            
            return True #visited and correct classification 

        for node in range(0,n):
            if visited[node]==-1:
                if dfs(node,0)==False:
                    return False
        return True 

            
                
