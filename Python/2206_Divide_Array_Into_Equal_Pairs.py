# Author: Kaustav Ghosh
# Problem: Divide Array Into Equal Pairs
# Approach: The pairs must each hold two equal numbers and every element must be used, so the array splits exactly when each distinct value occurs an even number of times; which elements are paired with which never matters. So the values are tallied once and the answer is whether every tally is even.

class Solution(object):
    def divideArray(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        counts = {}
        for value in nums:
            counts[value] = counts.get(value, 0) + 1
        for count in counts.values():
            if count % 2:
                return False
        return True
