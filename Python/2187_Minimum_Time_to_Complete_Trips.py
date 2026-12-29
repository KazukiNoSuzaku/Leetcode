# Author: Kaustav Ghosh
# Problem: Minimum Time to Complete Trips
# Approach: Buses run independently and never wait on one another, so by a given moment each bus has completed that moment divided by its own trip length, rounded down, and the fleet's total is the sum of those figures. That total only ever grows as the moment advances, which makes the moments that reach the required number of trips an unbroken upper range, so the earliest of them is found by binary searching the moment itself rather than simulating. The search starts bounded above by the fastest bus making every trip alone, which is always achievable, and each candidate is tested by one pass over the buses.

class Solution(object):
    def minimumTime(self, time, totalTrips):
        """
        :type time: List[int]
        :type totalTrips: int
        :rtype: int
        """
        def completed(moment):
            done = 0
            for length in time:
                done += moment // length
                if done >= totalTrips:
                    return True
            return False

        low = 1
        high = min(time) * totalTrips
        while low < high:
            middle = (low + high) // 2
            if completed(middle):
                high = middle
            else:
                low = middle + 1
        return low
