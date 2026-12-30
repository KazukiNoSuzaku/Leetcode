# Author: Kaustav Ghosh
# Problem: Append K Integers With Minimal Sum
# Approach: The appended numbers must be distinct positive integers absent from the array, and to keep the sum smallest they are simply the k smallest such numbers. Those form runs of consecutive integers lying in the gaps between the array's sorted distinct values, so the sorted values are walked once and each gap contributes a block of consecutive integers summed in closed form, stopping as soon as k numbers have been taken. If the array runs out before k is met the remaining numbers continue past the largest value, which is one final block.

class Solution(object):
    def minimalKSum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        def block(low, count):
            high = low + count - 1
            return (low + high) * count // 2

        total = 0
        wanted = k
        start = 1
        for value in sorted(set(nums)):
            if value <= start:
                start = value + 1
                continue
            available = value - start
            if available >= wanted:
                return total + block(start, wanted)
            total += block(start, available)
            wanted -= available
            start = value + 1
        return total + block(start, wanted)
