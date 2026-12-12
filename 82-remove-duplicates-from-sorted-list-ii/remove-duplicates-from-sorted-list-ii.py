# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def deleteDuplicates(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        # Create a dummy node to handle edge cases where the head is removed
        dummy = ListNode(0, head)
        prev = dummy
        curr = head
        
        while curr:
            # Check if the current node is the start of duplicates
            if curr.next and curr.val == curr.next.val:
                # Skip all nodes with the same value
                while curr.next and curr.val == curr.next.val:
                    curr = curr.next
                # Connect prev to the node right after the duplicates
                prev.next = curr.next
            else:
                # Current node is unique, move prev forward
                prev = prev.next
            
            # Move curr to the next node
            curr = curr.next
            
        return dummy.next
