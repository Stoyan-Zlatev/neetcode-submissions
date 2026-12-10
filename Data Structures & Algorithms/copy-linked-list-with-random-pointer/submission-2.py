"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        copy = {None:None}
        dummy = head
        while dummy:
            copy[dummy] = Node(dummy.val)
            dummy = dummy.next

        newHead = copy[head]
        while head:
            copy[head].next = copy[head.next]
            copy[head].random = copy[head.random]
            head = head.next

        return newHead