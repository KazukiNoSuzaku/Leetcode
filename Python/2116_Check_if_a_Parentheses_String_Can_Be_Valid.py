# Author: Kaustav Ghosh
# Problem: Check if a Parentheses String Can Be Valid
# Approach: A string of odd length can never balance, so that is settled first. Otherwise the test is that no prefix ever has more closing brackets than can be matched and no suffix has more opening brackets than can be matched, and the changeable positions act as wildcards that may serve as either. Sweeping left to right while treating every changeable position as an opening bracket gives the most generous running balance available, and if even that balance goes negative then some prefix is beyond rescue. Sweeping right to left while treating them as closing brackets does the mirror check for the suffixes. Passing both sweeps is enough, because the wildcards can then be assigned to satisfy the whole string at once.

class Solution(object):
    def canBeValid(self, s, locked):
        """
        :type s: str
        :type locked: str
        :rtype: bool
        """
        total = len(s)
        if total % 2 == 1:
            return False

        balance = 0
        for index in range(total):
            if locked[index] == '0' or s[index] == '(':
                balance += 1
            else:
                balance -= 1
            if balance < 0:
                return False

        balance = 0
        for index in range(total - 1, -1, -1):
            if locked[index] == '0' or s[index] == ')':
                balance += 1
            else:
                balance -= 1
            if balance < 0:
                return False
        return True
