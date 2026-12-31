# Author: Kaustav Ghosh
# Problem: Minimum Operations to Halve Array Sum
# Approach: Each operation halves one number, and halving the largest number available always removes the most from the running sum, so there is never a reason to touch anything else: any solution can be rewritten to halve the largest first without using more operations. A max-heap supplies that largest number each time, and the halved value goes back in because it may still be the largest. Halving produces fractions, so the values are kept as floating point doubles, which is exact here because every value starts as an integer and halving only shifts the exponent until the mantissa runs out, far beyond the few dozen operations the bounds allow.

from heapq import heapify, heapreplace

class Solution(object):
    def halveArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        heap = [-float(value) for value in nums]
        heapify(heap)
        total = float(sum(nums))
        target = total / 2.0

        removed = 0.0
        operations = 0
        while removed < target:
            largest = -heap[0]
            half = largest / 2.0
            removed += half
            heapreplace(heap, -half)
            operations += 1
        return operations
