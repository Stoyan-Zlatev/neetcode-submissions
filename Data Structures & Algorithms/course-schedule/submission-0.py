class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj_list = defaultdict(list)
        in_degree = [0] * numCourses
        for a,b in prerequisites:
            adj_list[b].append(a)
            in_degree[a] += 1

        q = deque([i for i in range(numCourses) if in_degree[i] == 0])
        count = 0
        while q:
            cur = q.popleft()
            count += 1

            for neighbor in adj_list[cur]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    q.append(neighbor)
        
        return count == numCourses