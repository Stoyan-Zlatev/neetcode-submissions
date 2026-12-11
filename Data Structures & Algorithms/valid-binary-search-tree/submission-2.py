# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        #   5
        # 2 4 6  9
        #1 3   7

        def dfs(root, min_, max_):
            if not root:
                return True

            if not (min_ < root.val < max_):
                return False

            left_bst = dfs(root.left, min_, root.val)
            right_bst = dfs(root.right, root.val, max_)

            return left_bst and right_bst

        return dfs(root, -float('inf'), float('inf'))