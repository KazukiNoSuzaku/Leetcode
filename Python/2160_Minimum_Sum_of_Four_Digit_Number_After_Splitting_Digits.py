# Author: Kaustav Ghosh
# Problem: Minimum Sum of Four Digit Number After Splitting Digits
# Approach: Splitting four digits into two numbers that add to as little as possible means making both numbers two digits long, since leaving three digits in one number would put some digit in the hundreds place and multiply it by a hundred. With both numbers two digits long, the sum is ten times the two digits in the tens places plus the two in the units places, so the two smallest digits belong in the tens places and the two largest in the units places. Sorting the four digits therefore settles it, and leading zeros are permitted, which is what lets a zero sit in a tens place and effectively shorten a number.

class Solution(object):
    def minimumSum(self, num):
        """
        :type num: int
        :rtype: int
        """
        digits = sorted(int(char) for char in str(num))
        return 10 * (digits[0] + digits[1]) + digits[2] + digits[3]
