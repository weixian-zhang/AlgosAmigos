class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None

from typing import Optional
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        seen = set()

        current = head

        while current:

            if current in seen:
                return True

            seen.add(current)

            current = current.next

        return False


n3 = ListNode(3)
n2 = ListNode(2)
n0= ListNode(0)
nm4 = ListNode(-4)
n3.next = n2
n2.next = n0
n0.next = nm4
nm4.next = n2

s = Solution()
s.hasCycle(n3)