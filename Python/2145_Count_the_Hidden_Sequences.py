# Author: Kaustav Ghosh
# Problem: Count the Hidden Sequences
# Approach: The differences fix the whole sequence up to its first value, since every later value is that first value plus the running total of the differences up to it. So the sequence's smallest and largest values are the first value plus the smallest and largest running totals, and keeping every value inside the allowed window means the first value must be high enough that the lowest value clears the floor and low enough that the highest clears the ceiling. Those two conditions carve out a contiguous stretch of starting values whose width is the window's width minus the spread of the running totals, so one pass tracking the running total's extremes gives the count, with a negative width meaning no sequence fits at all.

class Solution(object):
    def numberOfArrays(self, differences, lower, upper):
        """
        :type differences: List[int]
        :type lower: int
        :type upper: int
        :rtype: int
        """
        running = 0
        lowest = 0
        highest = 0
        for step in differences:
            running += step
            if running < lowest:
                lowest = running
            if running > highest:
                highest = running
        room = (upper - lower) - (highest - lowest) + 1
        return room if room > 0 else 0
