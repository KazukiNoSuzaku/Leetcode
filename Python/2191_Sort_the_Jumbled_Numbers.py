# Author: Kaustav Ghosh
# Problem: Sort the Jumbled Numbers
# Approach: The mapped value of a number is obtained by rewriting each of its digits through the mapping and reading the result as a number, taking care that a number of value zero still has one digit and that leading zeros produced by the mapping simply shrink the value. Sorting must keep numbers with equal mapped values in their original relative order, so the numbers are paired with their position and the sort key is the mapped value alone, relying on the sort being stable rather than adding the index to the key.

class Solution(object):
    def sortJumbled(self, mapping, nums):
        """
        :type mapping: List[int]
        :type nums: List[int]
        :rtype: List[int]
        """
        def mapped(value):
            if value == 0:
                return mapping[0]
            digits = []
            while value:
                digits.append(mapping[value % 10])
                value //= 10
            total = 0
            for digit in reversed(digits):
                total = total * 10 + digit
            return total

        return sorted(nums, key=mapped)
