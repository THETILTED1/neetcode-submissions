# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        prev, curr, fast = None, head, head
        for i in range(n):
            fast = fast.next
        while fast:
            prev = curr
            curr = curr.next
            fast = fast.next
        
        if prev:
            prev.next = curr.next
        
        if head == curr:
            head = head.next
        
        return head