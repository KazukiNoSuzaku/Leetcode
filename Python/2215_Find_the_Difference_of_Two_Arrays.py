# Author: Kaustav Ghosh
# Problem: Find the Difference of Two Arrays
# Approach: Both answers are about membership rather than multiplicity, so each array collapses to a set of its distinct values and the two results are the set differences in each direction. Duplicates inside an array disappear with the collapse, which is exactly what the required output demands.

class Solution(object):
    def findDifference(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[List[int]]
        """
        first = set(nums1)
        second = set(nums2)
        return [list(first - second), list(second - first)]
