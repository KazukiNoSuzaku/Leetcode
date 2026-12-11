# Author: Kaustav Ghosh
# Problem: Removing Minimum and Maximum From Array
# Approach: Deletions only ever happen at the two ends, so the elements removed form a prefix, a suffix, or one of each, and the only positions that matter are where the smallest and the largest value sit. Taking the earlier of the two positions and the later one, there are exactly three ways to reach both: eat inward from the front until the later position is gone, eat inward from the back until the earlier one is gone, or take the earlier from the front and the later from the back. Each of those costs is a short piece of arithmetic on the two positions and the length, so the answer is the smallest of three numbers with no scanning beyond locating the two extremes.

class Solution(object):
    def minimumDeletions(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total = len(nums)
        first = nums.index(min(nums))
        second = nums.index(max(nums))
        if first > second:
            first, second = second, first
        from_front = second + 1
        from_back = total - first
        from_both = first + 1 + total - second
        return min(from_front, from_back, from_both)
