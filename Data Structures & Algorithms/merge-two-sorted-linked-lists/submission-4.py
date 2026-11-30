# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()  # Sentinel node; dummy.next will be the real head
        curr = dummy

        while list1 and list2:
            if list1.val < list2.val:
                curr.next = list1   # Attach existing node from list1
                list1 = list1.next  # Advance list1 pointer
            else:
                curr.next = list2   # Attach existing node from list2
                list2 = list2.next  # Advance list2 pointer
            curr = curr.next        # Advance tail pointer

        # Attach whatever remains of list1 or list2 in O(1) time (None if both are empty)
        curr.next = list1 or list2

        return dummy.next
