# Author: Kaustav Ghosh
# Problem: Minimum Time to Finish the Race
# Approach: Lap times on one tire grow by a factor of at least two each lap, so a stint on a single tire is never worth extending once a lap would cost more than changing to a fresh tire of the same type; with the change cost bounded, that caps a useful stint at under twenty laps regardless of how many laps the race runs. So the best total for every stint length up to that cap is worked out once across all tyre types, after which the race is a sequence of stints and the cheapest way to cover a number of laps is the cheapest earlier total plus a change plus one stint. Treating the opening stint as preceded by a change of negative cost lets the first one go unpenalised without a separate case.

class Solution(object):
    def minimumFinishTime(self, tires, changeTime, numLaps):
        """
        :type tires: List[List[int]]
        :type changeTime: int
        :type numLaps: int
        :rtype: int
        """
        INFINITE = float('inf')
        cap = numLaps if numLaps < 20 else 20
        stint = [INFINITE] * (cap + 1)
        for first, factor in tires:
            lap = first
            total = 0
            laps = 1
            while laps <= cap and lap <= changeTime + first:
                total += lap
                if total < stint[laps]:
                    stint[laps] = total
                lap *= factor
                laps += 1

        best = [INFINITE] * (numLaps + 1)
        best[0] = -changeTime
        for done in range(1, numLaps + 1):
            reach = done if done < cap else cap
            for laps in range(1, reach + 1):
                if stint[laps] == INFINITE or best[done - laps] == INFINITE:
                    continue
                candidate = best[done - laps] + changeTime + stint[laps]
                if candidate < best[done]:
                    best[done] = candidate
        return best[numLaps]
