# Author: Kaustav Ghosh
# Problem: Maximum Employees to Be Invited to a Meeting
# Approach: Everyone points at exactly one other person, so following those pointers from anywhere eventually runs into a cycle, and only two seating shapes are possible. A cycle longer than two must be seated whole and alone around the table, since every member already has their favourite beside them and nobody else fits, so the best such cycle is one candidate. A mutual pair is different: the two sit beside each other and each can have a chain of admirers trailing away from them, and several such pairs with their chains can all share the table at once, so their combined total is the other candidate. Peeling away everyone with nobody pointing at them, in the manner of a topological order, both exposes the cycles and measures the longest chain arriving at each person along the way, after which the surviving cycles are traced once to classify them.

class Solution(object):
    def maximumInvitations(self, favorite):
        """
        :type favorite: List[int]
        :rtype: int
        """
        from collections import deque
        total = len(favorite)
        admirers = [0] * total
        for liked in favorite:
            admirers[liked] += 1

        chain = [1] * total
        seated = [False] * total
        queue = deque(person for person in range(total) if admirers[person] == 0)
        while queue:
            person = queue.popleft()
            seated[person] = True
            liked = favorite[person]
            if chain[person] + 1 > chain[liked]:
                chain[liked] = chain[person] + 1
            admirers[liked] -= 1
            if admirers[liked] == 0:
                queue.append(liked)

        longest_ring = 0
        paired_total = 0
        for start in range(total):
            if seated[start]:
                continue
            length = 0
            walker = start
            while not seated[walker]:
                seated[walker] = True
                length += 1
                walker = favorite[walker]
            if length == 2:
                paired_total += chain[start] + chain[favorite[start]]
            elif length > longest_ring:
                longest_ring = length
        return max(longest_ring, paired_total)
