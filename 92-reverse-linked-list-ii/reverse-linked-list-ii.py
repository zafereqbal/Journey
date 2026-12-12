# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def reverseBetween(self, head, left, right):
        """
        :type head: Optional[ListNode]
        :type left: int
        :type right: int
        :rtype: Optional[ListNode]
        """
        # Edge case: empty list or no reversal needed
        if not head or left == right:
            return head
        
        # Dummy node handles edge cases where reversal starts at the head (left = 1)
        dummy = ListNode(0, head)
        left_prev = dummy
        
        # 1. Reach the node just before position `left`
        for _ in range(left - 1):
            left_prev = left_prev.next
            
        # `curr` is the first node of the sublist to be reversed
        curr = left_prev.next
        prev = None
        
        # 2. Reverse the nodes from `left` to `right`
        for _ in range(right - left + 1):
            temp_next = curr.next
            curr.next = prev
            prev = curr
            curr = temp_next
            
        # 3. Reconnect the reversed sublist back into the original list
        # `left_prev.next` is still pointing to the original `left` node (now the tail of the reversed part)
        left_prev.next.next = curr
        # `prev` is now the new head of the reversed sublist (original `right` node)
        left_prev.next = prev
        
        return dummy.next
