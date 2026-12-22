# Author: Kaustav Ghosh
# Problem: Count Equal and Divisible Pairs in an Array
# Approach: A pair qualifies on two counts at once, that the two values match and that the product of their positions divides evenly by the given number, and the second condition ties the pair to where the elements sit rather than to what they are. With at most a hundred elements there are only a few thousand ordered pairs, so every pair of positions with the earlier one first is examined directly, which also keeps each qualifying pair counted exactly once without any reasoning about symmetry.

class Solution(object):
    def countPairs(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        total = len(nums)
        found = 0
        for first in range(total):
            for second in range(first + 1, total):
                if nums[first] == nums[second] and (first * second) % k == 0:
                    found += 1
        return found
