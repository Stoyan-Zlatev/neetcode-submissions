"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return node

        clones = {node: Node(node.val)}
        stack = [node]
        while stack:
            curr_node = stack.pop()
            for neighbor in curr_node.neighbors:
                if not neighbor in clones:
                    clones[neighbor] = Node(neighbor.val)
                    stack.append(neighbor)
                clones[curr_node].neighbors.append(clones[neighbor])
        return clones[node]


