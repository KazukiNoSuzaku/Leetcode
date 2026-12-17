# Author: Kaustav Ghosh
# Problem: Keep Multiplying Found Values by Two
# Approach: The process only ever asks whether a particular value is present, never where, so the array collapses to a set of its values and each check becomes a single lookup. Doubling at every hit means the chain of values examined grows geometrically, so it can only run a handful of steps before exceeding anything the array holds, and the loop ends the first time a value is absent. That absent value is the answer.

class Solution(object):
    def findFinalValue(self, nums, original):
        """
        :type nums: List[int]
        :type original: int
        :rtype: int
        """
        present = set(nums)
        value = original
        while value in present:
            value *= 2
        return value
