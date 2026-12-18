# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# 1-2-3-4-5-6-7-8-9 K=3
# 
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = head
        length = 0
        while dummy:
            dummy=dummy.next
            length+=1

        if length < k or k==1:
            return head
            
        start, end, prev = head, head, None
        for _ in range(k):
            nxt = end.next
            end.next = prev
            prev = end
            end = nxt
            if not end:
                return prev

        head = prev
        index = k
        while end:
            if index + k > length:
                start.next = end
                break
            prev_end = start
            prev = None
            start = end
            for _ in range(k):
                nxt = end.next
                end.next = prev
                prev = end
                end = nxt
            prev_end.next = prev
            index += k
            

        return head