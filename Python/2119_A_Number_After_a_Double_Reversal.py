# Author: Kaustav Ghosh
# Problem: A Number After a Double Reversal
# Approach: Reversing a number turns its trailing zeros into leading zeros, which a number cannot keep, so those digits are lost and reversing a second time can never bring them back. Every other digit survives the round trip unchanged, which means the number is restored exactly when it had no trailing zeros to lose. Zero itself is the one exception, since reversing it gives zero again, so the test is that the number is zero or that its last digit is not zero, needing no reversal to be performed at all.

class Solution(object):
    def isSameAfterReversals(self, num):
        """
        :type num: int
        :rtype: bool
        """
        return num == 0 or num % 10 != 0
