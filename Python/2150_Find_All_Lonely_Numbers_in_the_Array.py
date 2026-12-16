# Author: Kaustav Ghosh
# Problem: Find All Lonely Numbers in the Array
# Approach: A value is lonely when it occurs exactly once and neither of its two adjacent values occurs at all, both of which are questions about how often particular values appear rather than about positions. So the occurrences are tallied once, after which each distinct value is judged by three lookups: its own count being one, and the counts of the value below and the value above both being absent. Checking the distinct values rather than the array positions reports each lonely value once, and a value occurring more than once is rejected by the first lookup without consulting its neighbours.

class Solution(object):
    def findLonely(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        from collections import Counter
        counts = Counter(nums)
        return [value for value, times in counts.items()
                if times == 1 and value - 1 not in counts and value + 1 not in counts]
