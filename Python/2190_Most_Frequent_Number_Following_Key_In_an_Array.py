# Author: Kaustav Ghosh
# Problem: Most Frequent Number Following Key In an Array
# Approach: Only the positions immediately after an occurrence of the key matter, so one pass over adjacent pairs tallies the values found there and ignores everything else. The answer is the value with the largest tally, which the statement guarantees is unique so no tie-breaking rule is needed. Walking pairs rather than searching for the key separately keeps it to a single scan, and a key occurring at the very last position contributes nothing since there is no following value.

class Solution(object):
    def mostFrequent(self, nums, key):
        """
        :type nums: List[int]
        :type key: int
        :rtype: int
        """
        from collections import Counter
        following = Counter()
        for index in range(len(nums) - 1):
            if nums[index] == key:
                following[nums[index + 1]] += 1
        return max(following, key=lambda value: following[value])
