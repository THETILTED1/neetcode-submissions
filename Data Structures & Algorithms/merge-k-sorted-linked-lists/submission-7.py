# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution: 
    def mergeTwo(self, a, b):
        h1, h2 = a, b
        head = prev = curr = None
        while h1 or h2:
            v1 = h1.val if h1 else int(1e9)
            v2 = h2.val if h2 else int(1e9)
            if v1 < v2:
                curr = h1
                h1 = h1.next
            else:
                curr = h2
                h2 = h2.next
            
            if not head:
                head = curr
            if prev:
                prev.next = curr
            prev = curr

        return head

    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None
        
        while True:
            if len(lists) & 1:
                lists.append(None)
            tmp = []
            for i in range(0, len(lists), 2):
                tmp.append(self.mergeTwo(lists[i], lists[i + 1]))
            lists = tmp
            if len(lists) == 1:
                break
        
        return lists[0]




        