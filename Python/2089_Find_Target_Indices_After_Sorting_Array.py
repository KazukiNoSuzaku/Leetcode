# Author: Kaustav Ghosh
# Problem: Find Target Indices After Sorting Array
# Approach: Sorting is not actually required, because the positions the target would occupy are determined entirely by two counts: how many values fall strictly below it, which fixes where its run begins, and how many equal it, which fixes how long that run is. One pass over the array collects both counts, after which the answer is the consecutive stretch of indices starting at the smaller count and running for the larger. A target absent from the array gives a run of length zero, so the empty answer comes out of the same arithmetic.

class Solution(object):
    def targetIndices(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        smaller = 0
        equal = 0
        for value in nums:
            if value < target:
                smaller += 1
            elif value == target:
                equal += 1
        return list(range(smaller, smaller + equal))
