# Author: Kaustav Ghosh
# Problem: Find Three Consecutive Integers That Sum to a Given Number
# Approach: Three consecutive integers are the middle one with its neighbours either side, so their total is the middle one taken three times, the outer two cancelling out. That makes the target reachable exactly when it divides evenly by three, in which case the middle integer is the quotient and the triple follows immediately; otherwise no such triple exists at all. No searching is needed, just the divisibility test and one division.

class Solution(object):
    def sumOfThree(self, num):
        """
        :type num: int
        :rtype: List[int]
        """
        if num % 3 != 0:
            return []
        middle = num // 3
        return [middle - 1, middle, middle + 1]
