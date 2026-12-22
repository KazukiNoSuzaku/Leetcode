# Author: Kaustav Ghosh
# Problem: Count Integers With Even Digit Sum
# Approach: The bound reaches only a thousand, so every integer up to it is examined directly rather than reasoned about by digit position, which keeps the logic plainly correct. Each candidate's digits are added up by repeated division and the candidate counted when that total is even, which needs no string conversion and no special handling for how many digits a number happens to have.

class Solution(object):
    def countEven(self, num):
        """
        :type num: int
        :rtype: int
        """
        found = 0
        for candidate in range(1, num + 1):
            value = candidate
            digits = 0
            while value:
                digits += value % 10
                value //= 10
            if digits % 2 == 0:
                found += 1
        return found
