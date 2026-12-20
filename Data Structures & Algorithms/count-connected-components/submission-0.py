class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        neighbors = defaultdict(list)
        for a,b in edges:
            neighbors[a].append(b)  
            neighbors[b].append(a)

        components = 0
        visited = set()

        def dfs(root):
            visited.add(root)
            for neighbor in neighbors[root]:
                if not neighbor in visited:
                    dfs(neighbor)

        for i in range(n):
            if not i in visited:
                dfs(i)
                components += 1
                if len(visited) == n:
                    return components
            
        
        