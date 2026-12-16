class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # res = []
        # subset = []

        # def dfs(index):
        #     if index >= len(nums):
        #         res.append(subset.copy())
        #         return

        #     subset.append(nums[index])
        #     dfs(index+1)

        #     subset.pop()
        #     dfs(index+1)

        # dfs(0)
        # return res

        n = len(nums)
        res = []
        for i in range(1<<n):
            subset = [nums[j] for j in range(n) if (i&(1<<j))]
            res.append(subset)

        return res