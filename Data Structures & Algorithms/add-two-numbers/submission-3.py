# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr, rem = 0, 0
        head = ListNode()
        dummy = head
        while l1 or l2 or rem:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0
            curr = val1 + val2 + rem
            rem = curr // 10
            curr %= 10
            dummy.next = ListNode(curr)
            dummy = dummy.next
            l1, l2 = l1.next if l1 else None, l2.next if l2 else None
            
        return head.next
            