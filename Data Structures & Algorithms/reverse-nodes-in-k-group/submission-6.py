class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head or k == 1:
            return head

        dummy = ListNode(0, head)
        group_prev = dummy

        while True:
            # 1. Check if there are at least k nodes left (replaces the length pass)
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next

            group_next = kth.next

            # 2. Reverse the k nodes
            prev, curr = group_next, group_prev.next
            while curr != group_next:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            # 3. Reconnect with the previous group and advance
            new_group_prev = group_prev.next  # original start is now the end
            group_prev.next = kth             # kth is now the start
            group_prev = new_group_prev
