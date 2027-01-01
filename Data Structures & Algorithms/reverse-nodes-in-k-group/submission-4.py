# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def rev(self, start, until):
        curr, prev = start, None
        while curr is not until:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp
        
        return prev


    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        fast = slow = head
        firstrev = None
        lasttail = None
                
        while True:
            safe = True
            for i in range(k):
                if not fast:
                    safe = False
                    break
                fast = fast.next
            if not safe:
                break
            lastrev = self.rev(slow, fast)
            slow.next = fast
            if lasttail:
                lasttail.next = lastrev
            if not firstrev:
                firstrev = lastrev
            lasttail = slow
            slow = fast
        
        if not firstrev:
            return head
        return firstrev