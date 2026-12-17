# Author: Kaustav Ghosh
# Problem: Minimum Number of Lines to Cover Points
# Approach: With at most ten points, the state worth remembering is simply which points are already covered, so the search runs over those subsets and asks how many further lines the uncovered remainder needs. To avoid considering the same line many times over, each step fixes the lowest-numbered uncovered point, which must be covered by some line, and tries every other uncovered point as that line's partner; the line through the two then also sweeps up every remaining point lying on it, which a cross-product test identifies without ever computing a slope and so avoids both division and the vertical case. When no other uncovered point remains, the last one takes a line of its own. Memoising on the covered set keeps each subset settled once.

class Solution(object):
    def minimumLines(self, points):
        """
        :type points: List[List[int]]
        :rtype: int
        """
        total = len(points)
        complete = (1 << total) - 1

        def aligned(first, second, third):
            x1, y1 = points[first]
            x2, y2 = points[second]
            x3, y3 = points[third]
            return (x2 - x1) * (y3 - y1) == (x3 - x1) * (y2 - y1)

        memo = {}

        def fewest(covered):
            if covered == complete:
                return 0
            if covered in memo:
                return memo[covered]
            lowest = 0
            while covered >> lowest & 1:
                lowest += 1
            best = None
            paired = False
            for partner in range(lowest + 1, total):
                if covered >> partner & 1:
                    continue
                paired = True
                reached = covered | (1 << lowest) | (1 << partner)
                for other in range(partner + 1, total):
                    if not (reached >> other & 1) and aligned(lowest, partner, other):
                        reached |= 1 << other
                candidate = 1 + fewest(reached)
                if best is None or candidate < best:
                    best = candidate
            if not paired:
                best = 1 + fewest(covered | (1 << lowest))
            memo[covered] = best
            return best

        return fewest(0)
