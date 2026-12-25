class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def backtracking(s, path, index):
            if s == target:
                res.append(path.copy())
                return
            if s > target or index >= len(nums):
                return

            path.append(nums[index])
            backtracking(s+nums[index], path, index)
            path.pop()
            backtracking(s, path, index + 1)

        backtracking(0, [], 0)
        return res
