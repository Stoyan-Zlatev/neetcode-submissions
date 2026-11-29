class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        ### We iterate through min sum (which is the biggest num) and the biggest sum (when having just one subbarray (the original nums))
        l, r = max(nums), sum(nums)

        def canSplit(max_sum) -> bool:
            subarrays = 1
            curr_sum = 0
            for num in nums:
                if curr_sum + num > max_sum:
                    subarrays += 1
                    curr_sum = num
                else:
                    curr_sum += num
            return subarrays <= k

        while l < r:
            mid = l + (r - l) // 2
            if canSplit(mid):
                r=mid
            else:
                l = mid + 1

        return l
