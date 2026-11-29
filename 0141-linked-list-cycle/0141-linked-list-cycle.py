# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = set()
        while head:
            next1 = head.next
            head = next1
            if next1 in seen:
                return True
            else:
                seen.add(next1)
        return False


        