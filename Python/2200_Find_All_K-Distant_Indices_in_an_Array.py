# Author: Kaustav Ghosh
# Problem: Find All K-Distant Indices in an Array
# Approach: Every occurrence of the key makes a contiguous window of indices k-distant, so the answer is the union of those windows, which is itself a union of intervals in increasing order. Walking the occurrences in order and emitting each window while skipping indices already emitted keeps the output sorted and duplicate-free, and touches each index at most once beyond the scan for occurrences.

class Solution(object):
    def findKDistantIndices(self, nums, key, k):
        """
        :type nums: List[int]
        :type key: int
        :type k: int
        :rtype: List[int]
        """
        answer = []
        emitted = 0
        for position, value in enumerate(nums):
            if value != key:
                continue
            low = position - k
            if low < emitted:
                low = emitted
            high = position + k
            if high >= len(nums):
                high = len(nums) - 1
            for index in range(low, high + 1):
                answer.append(index)
            emitted = high + 1
        return answer
