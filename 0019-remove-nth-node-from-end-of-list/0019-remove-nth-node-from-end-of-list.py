# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """
        
        current = head
        counter = 0

        while current:
            current = current.next
            counter += 1
        
        if n == counter:
            return head.next

        current = head
        for i in range(counter - n - 1):
            current = current.next
        
        current.next = current.next.next

        return head

