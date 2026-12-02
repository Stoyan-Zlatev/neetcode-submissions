# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head
        prev, first = dummy, head
        while first and first.next:
            second = first.next
            first.next =second.next
            prev.next = second
            second.next = first
            prev = first
            first = first.next

        return dummy.next