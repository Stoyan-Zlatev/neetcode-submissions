# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        #Now reverse right
        right = slow.next
        prev = slow.next = None
        while right:
            right_next =right.next
            right.next = prev
            prev = right
            right = right_next

        # prev is the right reversed side and left is the start of the left side

        left, right =  head, prev
        while right:
            tmp1, tmp2 = left.next, right.next
            left.next = right
            right.next = tmp1
            left, right = tmp1, tmp2


        