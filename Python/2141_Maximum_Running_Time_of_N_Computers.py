# Author: Kaustav Ghosh
# Problem: Maximum Running Time of N Computers
# Approach: Batteries may be swapped freely at any instant, so no schedule needs constructing: a given running time is achievable exactly when the batteries together hold enough charge, where a battery contributes at most that running time's worth because one battery can only ever power one computer at a time. Capping each battery at the candidate time and comparing the total against the time multiplied by the number of computers therefore settles a candidate outright, and since a longer time is only harder the achievable times form an unbroken range, so the largest is found by binary search between zero and the total charge divided by the computer count.

class Solution(object):
    def maxRunTime(self, n, batteries):
        """
        :type n: int
        :type batteries: List[int]
        :rtype: int
        """
        def sustainable(minutes):
            available = 0
            needed = n * minutes
            for charge in batteries:
                available += charge if charge < minutes else minutes
                if available >= needed:
                    return True
            return available >= needed

        low = 0
        high = sum(batteries) // n
        while low < high:
            middle = (low + high + 1) // 2
            if sustainable(middle):
                low = middle
            else:
                high = middle - 1
        return low
