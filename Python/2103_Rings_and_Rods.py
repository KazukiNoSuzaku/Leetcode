# Author: Kaustav Ghosh
# Problem: Rings and Rods
# Approach: The description is a flat run of characters taken in pairs, each pair naming a colour and the rod it sits on, so reading it two characters at a time recovers every ring. A rod qualifies when all three colours appear on it, and how many rings of a colour a rod holds is irrelevant, so each rod only needs the set of colours seen on it rather than any counts. After one pass over the pairs, the answer is how many of those sets hold all three colours.

class Solution(object):
    def countPoints(self, rings):
        """
        :type rings: str
        :rtype: int
        """
        from collections import defaultdict
        rods = defaultdict(set)
        for index in range(0, len(rings), 2):
            rods[rings[index + 1]].add(rings[index])
        return sum(1 for colours in rods.values() if len(colours) == 3)
