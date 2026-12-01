# Author: Kaustav Ghosh
# Problem: Smallest Index With Equal Value
# Approach: The condition compares an index reduced modulo ten against the value stored there, so each position is judged entirely on its own and no precomputation helps. Scanning from the front means the first position that satisfies it is automatically the smallest such index, so the scan can stop there. If no position matches, there is no such index and minus one is returned.

class Solution(object):
    def smallestEqual(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        for index, value in enumerate(nums):
            if index % 10 == value:
                return index
        return -1
