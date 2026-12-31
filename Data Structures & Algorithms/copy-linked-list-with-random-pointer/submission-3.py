"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head is None:
            return None
        curr = head
        while curr:
            tmp = Node(curr.val, curr.next, None)
            curr.next = tmp
            curr = tmp.next
        curr = head
        while curr:
            if curr.random:
                curr.next.random = curr.random.next
            curr = curr.next.next
        curr = head.next
        while curr:
            if curr.next:
                curr.next = curr.next.next
            curr = curr.next
        return head.next