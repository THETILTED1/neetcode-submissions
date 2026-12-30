# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        h1, h2 = list1, list2
        head, curr, prev = None, None, None
        while h1 or h2:
            v1 = h1.val if h1 else int(1e9)
            v2 = h2.val if h2 else int(1e9)
            
            if v1 < v2:
                curr = h1
                h1 = h1.next
            else:
                curr = h2
                h2 = h2.next
            
            if head is None:
                head = curr
            
            if prev:
                prev.next = curr
            
            prev = curr
        
        return head

