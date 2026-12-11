# Author: Kaustav Ghosh
# Problem: Delete the Middle Node of a Linked List
# Approach: The node to remove sits at the position given by the length halved and rounded down, but the length is not known in advance and a second traversal can be avoided by advancing two pointers at different speeds: one moves a node at a time while the other moves two, so when the faster runs out the slower is standing exactly on the middle node. Removing a node from a singly linked list needs its predecessor, so the slower pointer's previous position is carried along and its link is redirected past the middle node. A list of one node has nothing left after the removal, which is reported as an empty list.

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def deleteMiddle(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if head.next is None:
            return None
        before = None
        slow = head
        fast = head
        while fast and fast.next:
            before = slow
            slow = slow.next
            fast = fast.next.next
        before.next = slow.next
        return head
