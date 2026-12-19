# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # iteratively or recuresevely go max left and process in-order


        # def dfs(root):
        #     nonlocal k, answer
        #     if k <= 0:
        #         return

        #     if not root:
        #         return

        #     dfs(root.left)
        #     k -= 1
        #     if k == 0:
        #         answer = root.val
        #         return
        #     dfs(root.right)

        # answer = None
        # dfs(root)
        # return answer
        curr = root
        stack = []
        while k > 0:
            while curr:
                stack.append(curr)
                curr=curr.left
            curr = stack.pop()
            k -= 1
            if k == 0:
                return curr.val
            curr = curr.right

        return curr.val