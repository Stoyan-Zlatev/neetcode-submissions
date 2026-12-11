class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Calculate suffix before-hand and prefix runtime
        suffix = [1] * len(nums)
        for i in range(len(nums) - 2, -1, -1):
            suffix[i] *= suffix[i+1] * nums[i+1]

        res = []
        left = 1
        for i in range(len(nums)):
            res.append(left * suffix[i])
            left *= nums[i]

        return res

