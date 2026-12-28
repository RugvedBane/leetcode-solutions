# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reorderList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: None Do not return anything, modify head in-place instead.
        """
        
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        
        second = slow.next
        slow.next = None

        prev = None
        current = second

        while current:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
        
        first = head
        second = prev

        while second:
            a, b = first.next, second.next
            first.next = second
            second.next = a
            first = a
            second = b
        
        