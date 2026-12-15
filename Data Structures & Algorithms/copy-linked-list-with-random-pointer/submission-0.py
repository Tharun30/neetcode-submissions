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
        oldmap= {None:None}

        curr =head
        
        while curr:
            copy = Node(curr.val)
            oldmap[curr] = copy
            curr = curr.next
        
        curr = head

        while curr:
            copy = oldmap[curr]
            copy.next = oldmap[curr.next]
            copy.random = oldmap[curr.random]
            curr = curr.next
        return oldmap[head]
