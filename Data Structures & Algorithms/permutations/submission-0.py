class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        def dfs(nums, visited, path):
            if len(path) == len(nums):
                result.append(path[:])
                return

            for num in nums:
                if not num in visited:
                    visited.add(num)
                    path.append(num)
                    dfs(nums, visited, path)
                    path.pop()
                    visited.remove(num)

        dfs(nums, set(), [])
        return result