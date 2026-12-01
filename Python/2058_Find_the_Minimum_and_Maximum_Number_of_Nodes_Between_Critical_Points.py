# Author: Kaustav Ghosh
# Problem: Find the Minimum and Maximum Number of Nodes Between Critical Points
# Approach: A critical point is recognised from a node together with its two neighbours, so a single walk holding the previous, current and next values identifies them all without storing the list. The widest distance is always between the first and last critical point, so only those two positions need keeping, while the narrowest must be between some adjacent pair and so is tracked as a running minimum of the gap to the previously seen one. Fewer than two critical points leaves no distance to report at all, which is the case answered with a pair of minus ones.

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def nodesBetweenCriticalPoints(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: List[int]
        """
        first = -1
        last = -1
        closest = -1
        position = 1
        previous = head
        current = head.next
        while current and current.next:
            if ((current.val > previous.val and current.val > current.next.val) or
                    (current.val < previous.val and current.val < current.next.val)):
                if first == -1:
                    first = position
                else:
                    gap = position - last
                    if closest == -1 or gap < closest:
                        closest = gap
                last = position
            previous = current
            current = current.next
            position += 1
        if closest == -1:
            return [-1, -1]
        return [closest, last - first]
