# Author: Kaustav Ghosh
# Problem: Number of Unique Flavors After Sharing K Candies
# Approach: The candies given away are a run of fixed length, so what is kept is everything outside one such run, and the quantity to maximise is how many distinct flavours remain outside it. Rebuilding that flavour set for each possible run would be quadratic, but the run's length never changes, so sliding it one place puts exactly one candy back into the kept pile and takes exactly one out. A tally of the kept flavours therefore updates in constant time per slide, and the number of distinct flavours kept is just how many entries that tally holds, which means dropping an entry the moment its count reaches zero is what keeps the size honest.

class Solution(object):
    def shareCandies(self, candies, k):
        """
        :type candies: List[int]
        :type k: int
        :rtype: int
        """
        from collections import Counter
        total = len(candies)
        kept = Counter(candies[k:])
        best = len(kept)
        for index in range(k, total):
            returning = candies[index - k]
            kept[returning] += 1
            leaving = candies[index]
            kept[leaving] -= 1
            if kept[leaving] == 0:
                del kept[leaving]
            if len(kept) > best:
                best = len(kept)
        return best
