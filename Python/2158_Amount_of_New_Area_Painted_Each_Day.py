# Author: Kaustav Ghosh
# Problem: Amount of New Area Painted Each Day
# Approach: Each unit of the number line is painted at most once over the whole schedule, so the total work is bounded by the line's length however many days there are, provided a day can skip straight over the stretches already finished. That skipping is what a union-find structure provides: every unit points at the next unit still unpainted at or after it, so a day starts at its own beginning, repeatedly jumps to the next unpainted unit, paints it and points it at its successor, and stops once the jump lands at or past the day's end. Painting a unit therefore happens exactly once across the entire run and each later jump over it costs almost nothing, with path compression keeping the chains short.

class Solution(object):
    def amountPainted(self, paint):
        """
        :type paint: List[List[int]]
        :rtype: List[int]
        """
        LIMIT = 50002
        nextFree = list(range(LIMIT + 1))

        def find(spot):
            root = spot
            while nextFree[root] != root:
                root = nextFree[root]
            while nextFree[spot] != root:
                nextFree[spot], spot = root, nextFree[spot]
            return root

        worklog = []
        for start, finish in paint:
            fresh = 0
            spot = find(start)
            while spot < finish:
                fresh += 1
                nextFree[spot] = spot + 1
                spot = find(spot + 1)
            worklog.append(fresh)
        return worklog
