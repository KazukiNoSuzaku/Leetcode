# Author: Kaustav Ghosh
# Problem: Find Subsequence of Length K With the Largest Sum
# Approach: The sum depends only on which values are taken and not on their order, so the largest sum comes from the requested number of largest values, while the answer must list them in the order they appear in the array. Sorting the positions by the value standing there, rather than sorting the values, keeps the two concerns separate: the leading positions of that sorted order identify exactly which entries to keep, and sweeping the array once and emitting the kept positions restores the original order. Working with positions also handles repeated values correctly, since two equal values occupy different positions and only as many as are needed are kept.

class Solution(object):
    def maxSubsequence(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        ranked = sorted(range(len(nums)), key=lambda index: nums[index], reverse=True)
        keep = set(ranked[:k])
        return [nums[index] for index in range(len(nums)) if index in keep]
