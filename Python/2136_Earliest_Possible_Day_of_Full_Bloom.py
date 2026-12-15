# Author: Kaustav Ghosh
# Problem: Earliest Possible Day of Full Bloom
# Approach: Only one seed can be planted at a time but all of them grow at once, so the total planting work is fixed no matter the order and the only thing the order decides is how much growing time overlaps with the planting that follows. A seed that grows slowly should therefore be planted early, so its long wait runs alongside the remaining planting rather than trailing after everything; swapping any adjacent pair out of that order can only push the later bloom further out. With the seeds sorted by growing time from slowest to fastest, the planting days accumulate and each seed blooms at the moment its own planting finishes plus its growing time, so the answer is the latest of those moments.

class Solution(object):
    def earliestFullBloom(self, plantTime, growTime):
        """
        :type plantTime: List[int]
        :type growTime: List[int]
        :rtype: int
        """
        order = sorted(zip(growTime, plantTime), reverse=True)
        planted = 0
        latest = 0
        for grow, plant in order:
            planted += plant
            if planted + grow > latest:
                latest = planted + grow
        return latest
