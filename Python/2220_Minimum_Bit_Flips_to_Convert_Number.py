# Author: Kaustav Ghosh
# Problem: Minimum Bit Flips to Convert Number
# Approach: A flip changes exactly one bit, and the bits are independent, so the cheapest conversion flips precisely the positions where the two numbers disagree and nothing else. The exclusive or marks exactly those positions, making the answer the number of ones in it.

class Solution(object):
    def minBitFlips(self, start, goal):
        """
        :type start: int
        :type goal: int
        :rtype: int
        """
        differing = start ^ goal
        flips = 0
        while differing:
            differing &= differing - 1
            flips += 1
        return flips
