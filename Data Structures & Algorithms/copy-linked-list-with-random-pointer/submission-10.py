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

        curr = head
        while curr:
            temp = curr.next
            new = Node(curr.val, next = temp)
            curr.next = new
            curr = curr.next.next

        curr = head

        while curr:
            new = curr.next
            if curr.random:
                new.random = curr.random.next
            curr = curr.next.next

        dummy = Node(0)
        now = dummy

        curr = head
        while curr:
            now.next = curr.next
            curr.next = curr.next.next
            now = now.next
            curr = curr.next

        return dummy.next
            
        