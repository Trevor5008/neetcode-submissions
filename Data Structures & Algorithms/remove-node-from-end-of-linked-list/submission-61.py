# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next
        
        m = length - n
        if m <= 0: return head.next
        prev = curr = head

        while m > 0:
            prev = curr
            curr = curr.next
            m -= 1

        prev.next = prev.next.next
        return head