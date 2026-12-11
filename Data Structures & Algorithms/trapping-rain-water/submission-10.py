class Solution:
    def trap(self, height: List[int]) -> int:
        # Two pointers, keep local leftMax and rightMax and substract the current from the smaller range
        left, right = 0, len(height) - 1
        leftMax, rightMax = 0, 0
        result = 0
        while left <= right:
            if leftMax <= rightMax:
                leftMax = max(leftMax, height[left])
                result += leftMax - height[left]
                left += 1
            else:
                rightMax = max(rightMax, height[right])
                result += rightMax - height[right]
                right -= 1

        return result