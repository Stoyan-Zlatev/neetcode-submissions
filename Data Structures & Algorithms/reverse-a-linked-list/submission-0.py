# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = head
        prev = None
        # node -> node.next
        # node <- node.next <- node.next
        #[0,1,2,3]
        # 0 -> 1, None<-0 <- 1
        while dummy:
            next_dummy = dummy.next
            dummy.next = prev
            prev = dummy
            if not next_dummy:
                return dummy
            dummy = next_dummy

        return dummy