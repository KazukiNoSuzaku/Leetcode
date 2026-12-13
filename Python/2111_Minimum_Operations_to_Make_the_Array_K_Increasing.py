# Author: Kaustav Ghosh
# Problem: Minimum Operations to Make the Array K-Increasing
# Approach: The requirement only ever compares positions a fixed stride apart, so the array splits into that many independent chains, each made of the positions sharing a remainder, and the chains can be fixed one at a time. Within a chain every element may be rewritten to anything, so the cheapest repair keeps as many elements as possible in place provided those kept already form a non-decreasing run; everything else is overwritten, and any gap can be filled because the values are unconstrained. So each chain costs its length minus its longest non-decreasing subsequence, and that length is found by patience sorting: a running list of the smallest achievable tail per subsequence length, where each value replaces the first tail strictly greater than it, which the binary search locates.

class Solution(object):
    def kIncreasing(self, arr, k):
        """
        :type arr: List[int]
        :type k: int
        :rtype: int
        """
        import bisect
        total = len(arr)
        changes = 0
        for start in range(k):
            tails = []
            length = 0
            for index in range(start, total, k):
                value = arr[index]
                length += 1
                spot = bisect.bisect_right(tails, value)
                if spot == len(tails):
                    tails.append(value)
                else:
                    tails[spot] = value
            changes += length - len(tails)
        return changes
