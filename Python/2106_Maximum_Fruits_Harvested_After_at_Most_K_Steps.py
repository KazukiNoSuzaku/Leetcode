# Author: Kaustav Ghosh
# Problem: Maximum Fruits Harvested After at Most K Steps
# Approach: Whatever route is taken, the fruits collected are exactly those in one contiguous stretch of positions, because walking to the two extremes of the route sweeps up everything between them. Reaching both ends of a stretch costs its width plus the walk out to whichever end is nearer the start, so a stretch is affordable when that figure fits the step budget, and widening a stretch only makes it dearer. That makes the affordable stretches a sliding window over the given positions: the right edge advances through them while the left edge is dragged forward whenever the stretch becomes unaffordable, and a running total of the amounts lets each window's harvest be read as a difference of two prefix sums.

class Solution(object):
    def maxTotalFruits(self, fruits, startPos, k):
        """
        :type fruits: List[List[int]]
        :type startPos: int
        :type k: int
        :rtype: int
        """
        total = len(fruits)
        positions = [spot for spot, _amount in fruits]
        gathered = [0] * (total + 1)
        for index in range(total):
            gathered[index + 1] = gathered[index] + fruits[index][1]

        best = 0
        left = 0
        for right in range(total):
            far = positions[right]
            while left <= right:
                near = positions[left]
                reach = far - near
                detour = abs(startPos - near)
                other = abs(far - startPos)
                if detour > other:
                    detour = other
                if reach + detour <= k:
                    break
                left += 1
            if left <= right:
                harvest = gathered[right + 1] - gathered[left]
                if harvest > best:
                    best = harvest
        return best
