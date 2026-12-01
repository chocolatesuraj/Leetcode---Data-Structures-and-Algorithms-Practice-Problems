class Solution:
    def findChampion(self, n: int, edges: List[List[int]]) -> int:
        adj=defaultdict(list)
        for edge in edges:
            adj[edge[0]].append(edge[1])
        print(adj)
        def dfs(node):
            stack=[node]
            while stack:
                # print(stack)
                curr=stack.pop()
                # print("visited",visited)
                visited.add(curr)
                for n in adj[curr]:
                    # print(n)
                    if n not in visited:
                        stack.append(n)


        for node in range(0,n):
            visited=set()
            dfs(node)
            # print(visited)
            if len(visited)==n:
                return node 

        return -1 


                

            
