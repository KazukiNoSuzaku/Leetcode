# Author: Kaustav Ghosh
# Problem: Maximum Sum Score of Array
# Approach: The score at an index is the larger of the sum up to that index and the sum from it onward, and both of those can be carried along a single scan rather than recomputed: the prefix grows by the current element while the suffix, started at the whole total, shrinks by it afterwards. Values can be negative, so the running answer starts below every possible score rather than at zero.

class Solution(object):
    def maximumSumScore(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        prefix = 0
        suffix = sum(nums)
        best = float('-inf')
        for value in nums:
            prefix += value
            if prefix > best:
                best = prefix
            if suffix > best:
                best = suffix
            suffix -= value
        return best
