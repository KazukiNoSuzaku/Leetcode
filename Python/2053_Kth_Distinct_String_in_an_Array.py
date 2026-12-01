# Author: Kaustav Ghosh
# Problem: Kth Distinct String in an Array
# Approach: A string is distinct when it appears exactly once in the whole array, which cannot be judged from a single position, so the occurrences are tallied in one pass first. A second pass then walks the array in its original order, because the ranking asked for is by first appearance rather than alphabetical, and counts down the distinct strings until the requested one is reached. If the array runs out before the count is satisfied there are fewer than the requested number of distinct strings, and the empty string is returned.

class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        from collections import Counter
        counts = Counter(arr)
        remaining = k
        for text in arr:
            if counts[text] == 1:
                remaining -= 1
                if remaining == 0:
                    return text
        return ''
