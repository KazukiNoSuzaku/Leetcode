# Author: Kaustav Ghosh
# Problem: Count Hills and Valleys in an Array
# Approach: Equal adjacent values belong to the same part of the shape, so a run of equal values counts at most once and is compared against its closest unequal neighbours on either side. Collapsing each run to a single value turns the question into a plain check of every interior position against its two neighbours, after which a position is a hill when it exceeds both and a valley when it falls below both.

class Solution(object):
    def countHillValley(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        shape = []
        for value in nums:
            if not shape or shape[-1] != value:
                shape.append(value)

        count = 0
        for index in range(1, len(shape) - 1):
            left, middle, right = shape[index - 1], shape[index], shape[index + 1]
            if (middle > left and middle > right) or (middle < left and middle < right):
                count += 1
        return count
