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
        prev = None
        while l1 and l2:
            curr = l1.val + l2.val + rem
            rem = curr // 10
            curr %= 10
            dummy.val = curr
            prev = dummy
            dummy.next = ListNode()
            dummy = dummy.next
            l1, l2 = l1.next, l2.next
            
        # 99 + 9
        while l1:
            curr = l1.val + rem
            rem = curr // 10
            curr %= 10
            dummy.val = curr
            prev = dummy
            dummy.next = ListNode()
            dummy = dummy.next
            l1=l1.next

        while l2:
            curr = l2.val + rem
            rem = curr // 10
            curr %= 10
            dummy.val = curr
            prev = dummy
            dummy.next = ListNode()
            dummy = dummy.next
            l2=l2.next

        if rem > 0:
            dummy.val = rem
        else:
            prev.next=None

        return head
            