# Author: Kaustav Ghosh
# Problem: Reverse Nodes in Even Length Groups
# Approach: The group sizes are fixed in advance as one, two, three and so on, so the list is walked once while a counter says how long the next group should be, and the final group simply takes whatever nodes are left, which may be fewer. What decides a reversal is the group's actual length rather than its intended one, so each group's nodes are gathered first and the length checked afterwards. Reversing is then done by writing the gathered values back in the opposite order, which leaves the list identical to relinking the nodes while needing no pointer surgery. Since the sizes grow, the number of groups is only about the square root of the length and the largest group holds a few hundred nodes at most.

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def reverseEvenLengthGroups(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        node = head
        wanted = 1
        while node:
            group = []
            probe = node
            while probe and len(group) < wanted:
                group.append(probe)
                probe = probe.next
            if len(group) % 2 == 0:
                values = [member.val for member in group]
                values.reverse()
                for member, value in zip(group, values):
                    member.val = value
            node = probe
            wanted += 1
        return head
