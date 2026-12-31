# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        h1, h2 = l1, l2
        head = prev = None
        carry = 0
        while h1 or h2:
            v1, v2 = 0, 0
            if h1:
                v1 = h1.val
                h1 = h1.next
            if h2:
                v2 = h2.val
                h2 = h2.next
            #print(carry, v1, v2)
            carry += v1 + v2
            tmp = ListNode(carry % 10, None)
            if head is None:
                head = tmp
            carry //= 10
            if prev:
                prev.next = tmp
            prev = tmp

        if carry > 0:
            tmp = ListNode(carry, None)
            prev.next = tmp
        
        return head
