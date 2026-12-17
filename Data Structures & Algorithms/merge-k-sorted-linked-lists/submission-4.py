# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # head = ListNode()
        # dummy = head

        # heap = []
        # for index in range(len(lists)):
        #     if lists[index]:
        #         heapq.heappush(heap, (lists[index].val, index))

        # while heap:
        #     curr_val, curr_index = heapq.heappop(heap)
        #     dummy.next = ListNode(curr_val)
        #     dummy = dummy.next
        #     if lists[curr_index].next:
        #         lists[curr_index] = lists[curr_index].next
        #         heapq.heappush(heap, (lists[curr_index].val, curr_index))

        # return head.next
        if not lists:
            return None

        curr_length = len(lists)
        while curr_length >  1:
            write_idx = 0
            for index in range(0,curr_length-1,2):
                lists[write_idx] = self.merge(lists[index], lists[index+1])
                write_idx += 1
            if curr_length & 1:
                lists[write_idx] = lists[curr_length-1]
                write_idx += 1
            curr_length = write_idx

        return lists[0]

    def merge(self, list1, list2):
        result = ListNode()
        dummy = result
        while list1 and list2:
            if list1.val < list2.val:
                dummy.next = ListNode(list1.val)
                list1 = list1.next
            else:
                dummy.next=ListNode(list2.val)
                list2 = list2.next
            dummy=dummy.next

        while list1:
            dummy.next = ListNode(list1.val)
            list1 = list1.next
            dummy=dummy.next

        while list2:
            dummy.next = ListNode(list2.val)
            list2 = list2.next
            dummy=dummy.next

        return result.next