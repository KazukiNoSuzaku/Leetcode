# Author: Kaustav Ghosh
# Problem: Two Furthest Houses With Different Colors
# Approach: The widest qualifying pair must involve either the first house or the last one, because if neither end took part then moving one chosen house outward towards the nearer end would only widen the gap, and some house out there must differ in colour from the other chosen house or every house between them would share one colour. So it is enough to compare the first house against every house to its right and the last house against every house to its left, keeping the largest gap where the colours differ. That is two sweeps rather than every pair.

class Solution(object):
    def maxDistance(self, colors):
        """
        :type colors: List[int]
        :rtype: int
        """
        total = len(colors)
        best = 0
        for index in range(1, total):
            if colors[index] != colors[0] and index > best:
                best = index
        for index in range(total - 1):
            if colors[index] != colors[total - 1] and total - 1 - index > best:
                best = total - 1 - index
        return best
