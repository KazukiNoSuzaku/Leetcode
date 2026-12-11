# Author: Kaustav Ghosh
# Problem: Find Good Days to Rob the Bank
# Approach: A day qualifies when the guard counts never rise across the stretch leading up to it and never fall across the stretch leading away, so for each day it is enough to know how far back the non-increasing run reaches and how far forward the non-decreasing run reaches. Both are running lengths rather than repeated scans: walking forward, a day extends the previous day's backward run by one whenever it does not exceed its predecessor and resets to nothing otherwise, and walking backward does the mirror image. A day is then reported when both its runs are at least as long as the required window, which for a window of zero accepts every day without a special case.

class Solution(object):
    def goodDaysToRobBank(self, security, time):
        """
        :type security: List[int]
        :type time: int
        :rtype: List[int]
        """
        total = len(security)
        falling = [0] * total
        for day in range(1, total):
            if security[day] <= security[day - 1]:
                falling[day] = falling[day - 1] + 1
        rising = [0] * total
        for day in range(total - 2, -1, -1):
            if security[day] <= security[day + 1]:
                rising[day] = rising[day + 1] + 1
        return [day for day in range(total)
                if falling[day] >= time and rising[day] >= time]
