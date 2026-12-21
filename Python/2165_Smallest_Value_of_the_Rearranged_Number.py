# Author: Kaustav Ghosh
# Problem: Smallest Value of the Rearranged Number
# Approach: For a negative number the value is smallest when its magnitude is largest, so the digits go in descending order; for a positive number the magnitude should be smallest, so they go in ascending order. Ascending order alone would put any zeros at the front, which is forbidden, so the first non-zero digit is moved ahead of them, leaving the zeros immediately behind it where they do the least harm. Zero itself has no non-zero digit and simply stays zero, which the same handling covers since there is nothing to move.

class Solution(object):
    def smallestNumber(self, num):
        """
        :type num: int
        :rtype: int
        """
        if num == 0:
            return 0
        if num < 0:
            digits = sorted(str(-num), reverse=True)
            return -int(''.join(digits))
        digits = sorted(str(num))
        first = 0
        while digits[first] == '0':
            first += 1
        digits[0], digits[first] = digits[first], digits[0]
        return int(''.join(digits))
