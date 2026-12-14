# Author: Kaustav Ghosh
# Problem: Maximum Twin Sum of a Linked List
# Approach: A twin pairs a node with the one the same distance from the far end, which a singly linked list cannot reach by walking backwards, so the values are read off into a list in one pass and the pairing becomes an index from each end closing inward. Pairing the first with the last, the second with the second-last and so on covers every twin exactly once, and the largest of those sums is the answer. The list length is guaranteed even, so the two indices always meet cleanly with no middle element left over.

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def pairSum(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: int
        """
        values = []
        node = head
        while node:
            values.append(node.val)
            node = node.next
        best = 0
        left = 0
        right = len(values) - 1
        while left < right:
            total = values[left] + values[right]
            if total > best:
                best = total
            left += 1
            right -= 1
        return best
