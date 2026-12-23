# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        lesser = ListNode(0)
        greater = ListNode(0)

        lhead, ghead = lesser, greater
        while head:
            if head.val < x:
                lhead.next = head
                lhead = lhead.next
            else:
                ghead.next = head
                ghead = ghead.next
            head = head.next

        ghead.next = None
        lhead.next = greater.next

        return lesser.next