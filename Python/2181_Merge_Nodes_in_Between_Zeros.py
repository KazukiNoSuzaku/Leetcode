# Author: Kaustav Ghosh
# Problem: Merge Nodes in Between Zeros
# Approach: The zeros act purely as separators and the list is guaranteed to begin and end with one and never to hold two in a row, so a single walk can accumulate the values between consecutive zeros and emit one node per completed group. Rather than building a new list and then joining it, the walk writes each total straight onto the zero node that opened its group, which turns that node into the group's result and lets the links be redirected as the walk proceeds. The final zero closes the last group and is dropped by severing the link after it.

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def mergeNodes(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        answer = head
        writing = head
        node = head.next
        running = 0
        while node:
            if node.val == 0:
                writing.val = running
                running = 0
                if node.next:
                    writing.next = node
                    writing = node
                else:
                    writing.next = None
            else:
                running += node.val
            node = node.next
        return answer
