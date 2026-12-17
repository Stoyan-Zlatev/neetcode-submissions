class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = nums[0]
        fast = nums[nums[0]]
        while slow != fast:
            slow = nums[slow]
            fast = nums[nums[fast]]

        temp_slow = 0
        while slow != temp_slow:
            temp_slow = nums[temp_slow]
            slow = nums[slow]

        return slow