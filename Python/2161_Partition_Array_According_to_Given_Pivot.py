# Author: Kaustav Ghosh
# Problem: Partition Array According to Given Pivot
# Approach: The result is the elements below the pivot, then those equal to it, then those above, with the relative order inside the first and last groups preserved. Collecting the three groups in one left-to-right pass naturally preserves that order, since each group receives its members in the order they were met, and joining the three lists end to end produces the arrangement asked for. The middle group needs only a count rather than a list, because every element in it equals the pivot, but keeping it as a list costs nothing and keeps the assembly uniform.

class Solution(object):
    def pivotArray(self, nums, pivot):
        """
        :type nums: List[int]
        :type pivot: int
        :rtype: List[int]
        """
        below = []
        equal = []
        above = []
        for value in nums:
            if value < pivot:
                below.append(value)
            elif value > pivot:
                above.append(value)
            else:
                equal.append(value)
        return below + equal + above
