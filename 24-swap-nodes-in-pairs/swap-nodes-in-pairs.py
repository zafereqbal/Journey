# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution(object):

  def swapPairs(self, head):
    """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
    dummy = ListNode(0, head)
    prev = dummy
    curr = head

    while curr and curr.next:
      # Save pointers
      next_pair = curr.next.next
      second = curr.next

      # Reverse current pair
      second.next = curr
      curr.next = next_pair
      prev.next = second

      # Update pointers for next iteration
      prev = curr
      curr = next_pair

    return dummy.next
