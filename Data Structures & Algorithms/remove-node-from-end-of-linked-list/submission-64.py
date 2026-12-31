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
        
        k = length - n
        prev, curr = head, head
        if k == 0: return prev.next
        while k > 0:
            k -= 1
            prev = curr
            curr = curr.next
        
        prev.next = curr.next
        return head