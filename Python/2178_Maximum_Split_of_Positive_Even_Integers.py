# Author: Kaustav Ghosh
# Problem: Maximum Split of Positive Even Integers
# Approach: A sum of distinct positive even numbers is itself even, so an odd target admits no split at all. For an even target the count of parts is maximised by keeping each part as small as possible, which means taking two, then four, then six and so on while enough remains to cover the next one. Once the remainder can no longer cover the next part it cannot be left on its own either, since it would either be smaller than a part already used or duplicate one, so it is folded into the last part taken; that keeps every part distinct and even because the remainder is even and adding it only pushes the last part further above all the others.

class Solution(object):
    def maximumEvenSplit(self, finalSum):
        """
        :type finalSum: int
        :rtype: List[int]
        """
        if finalSum % 2 == 1:
            return []
        parts = []
        candidate = 2
        remaining = finalSum
        while remaining >= candidate:
            parts.append(candidate)
            remaining -= candidate
            candidate += 2
        parts[-1] += remaining
        return parts
