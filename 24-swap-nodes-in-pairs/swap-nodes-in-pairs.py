# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode) -> ListNode:
        dummy = ListNode(0)
        dummy.next = head
        prev_node = dummy

        while head and head.next:
            first_node = head
            second_node = head.next

            # Swap the pair
            prev_node.next = second_node
            first_node.next = second_node.next
            second_node.next = first_node

            # Move pointers forward
            prev_node = first_node
            head = first_node.next

        return dummy.next