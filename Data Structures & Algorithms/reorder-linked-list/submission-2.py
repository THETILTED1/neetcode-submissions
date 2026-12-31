# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        n = 0
        slow = head
        while slow:
            n += 1
            slow = slow.next

        fast = head
        for i in range((n + 1) // 2 - 1):
            fast = fast.next
        tmp = fast.next
        fast.next = None
        fast = tmp
        prev = None
        while fast:
            tmp = fast.next
            fast.next = prev
            prev = fast
            fast = tmp

        for i in range(0, n // 2):
            t1, t2 = head.next, prev.next
            head.next = prev
            prev.next = t1
            head = t1
            prev = t2

