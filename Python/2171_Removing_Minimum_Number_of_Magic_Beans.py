# Author: Kaustav Ghosh
# Problem: Removing Minimum Number of Magic Beans
# Approach: Beans can only be taken away, never added, so every bag that keeps any beans must end up holding the same amount, and that amount can be no more than the bag's original contents. Sorting the bags makes the choice explicit: if the surviving amount is the contents of some bag, then every bag before it in the order is emptied entirely and every bag from it onwards is trimmed down to that amount. The beans kept under that choice are therefore the amount multiplied by how many bags sit at or after it, so the removal is the grand total minus that product, and taking the smallest removal over every bag as the survivor settles the answer in one pass after sorting.

class Solution(object):
    def minimumRemoval(self, beans):
        """
        :type beans: List[int]
        :rtype: int
        """
        beans.sort()
        total = sum(beans)
        count = len(beans)
        best = total
        for index, amount in enumerate(beans):
            removed = total - amount * (count - index)
            if removed < best:
                best = removed
        return best
