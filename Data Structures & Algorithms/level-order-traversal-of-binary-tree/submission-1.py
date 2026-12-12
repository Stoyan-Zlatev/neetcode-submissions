# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        q = deque()
        q.append(1)
        q.append(root)
        count = 1
        res = []
        while q:
            level_nodes = q.popleft()
            count = 0
            temp_arr = []
            for _ in range(level_nodes):
                curr_node = q.popleft()
                temp_arr.append(curr_node.val)
                if curr_node.left:
                    q.append(curr_node.left)
                    count += 1
                if curr_node.right:
                    q.append(curr_node.right)
                    count += 1
            
            res.append(temp_arr)
            if count == 0:
                break
            q.appendleft(count)
            

        return res
            