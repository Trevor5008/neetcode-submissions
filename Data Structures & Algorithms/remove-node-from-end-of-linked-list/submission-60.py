# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length, curr = 0, head
        while curr:
            length += 1
            curr = curr.next
        move = length - n
        prev, curr = None, head
        if move == 0: return curr.next
        while move > 0:
            move -= 1
            prev, curr = curr, curr.next
        prev.next = curr.next
        return head