# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0,head)  # does ListNode()+dummy.next = head in one line
        prev = dummy
        curr = head
        for i in range(n):
            curr = curr.next
        while curr:
            prev= prev.next 
            curr = curr.next 
        prev.next = prev.next.next   
        return dummy.next
        