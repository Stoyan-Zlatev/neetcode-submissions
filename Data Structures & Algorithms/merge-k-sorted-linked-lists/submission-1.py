# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        head = ListNode()
        dummy = head

        heap = []
        for index in range(len(lists)):
            if lists[index]:
                heapq.heappush(heap, (lists[index].val, index))

        while heap:
            curr_val, curr_index = heapq.heappop(heap)
            dummy.next = ListNode(curr_val)
            dummy = dummy.next
            if lists[curr_index].next:
                lists[curr_index] = lists[curr_index].next
                heapq.heappush(heap, (lists[curr_index].val, curr_index))

        return head.next