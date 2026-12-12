# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = deque()
        q.append(root)
        res = []
        while q:
            count = len(q)
            temp_arr = []
            for _ in range(count):
                curr_node = q.popleft()
                if curr_node:
                    temp_arr.append(curr_node.val)
                    q.append(curr_node.left)
                    q.append(curr_node.right)
            
            if temp_arr:
                res.append(temp_arr)

            

        return res
            