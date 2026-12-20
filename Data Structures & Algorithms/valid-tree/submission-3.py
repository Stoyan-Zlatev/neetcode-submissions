class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not (n - 1) == len(edges):
            return False

        neighbors = defaultdict(list)
        for a,b in edges:
            neighbors[a].append(b)
            neighbors[b].append(a)

        visited = {0}
        q = deque([(0, -1)])
        while q:
            curr, parent = q.popleft()
            for neighbor in neighbors[curr]:
                if not neighbor in visited:
                    q.append((neighbor, curr))
                    visited.add(neighbor)
                elif parent != neighbor:
                    return False

        return len(visited) == n

        # visited = set()
        # def dfs(root, parent):
        #     visited.add(root)
        #     for neighbor in neighbors[root]:
        #         if not neighbor in visited:
        #             if not dfs(neighbor, root):
        #                 return False
        #         elif neighbor != parent:
        #             return False
        #     return True
        
        

        # return dfs(0, -1) and len(visited) == n
