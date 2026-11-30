# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head  # Using 'curr' (or 'head' directly) is clearer than 'dummy'

        while curr:
            next_node = curr.next  # Save reference to the rest of the list
            curr.next = prev       # Mutate: reverse the current node's pointer
            prev = curr            # Rebind: advance prev forward
            curr = next_node       # Rebind: advance curr forward

        # When curr becomes None, prev points to the last non-None node (new head)
        return prev

