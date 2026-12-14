# Author: Kaustav Ghosh
# Problem: Intervals Between Identical Elements
# Approach: Only positions holding the same value ever contribute to one another, so the positions are grouped by value and each group handled on its own. Within a group the positions are already in increasing order, which means for any one of them the earlier positions all lie to the left and the later ones all to the right, so the sum of absolute gaps splits into two closed-form pieces: the count of earlier positions times the current one minus their total, plus their total subtracted the other way round for the later ones. Carrying a running total of the positions already passed, alongside the group's overall total, gives both pieces in constant time per position, so the whole array is handled in one pass per group.

class Solution(object):
    def getDistances(self, arr):
        """
        :type arr: List[int]
        :rtype: List[int]
        """
        from collections import defaultdict
        places = defaultdict(list)
        for index, value in enumerate(arr):
            places[value].append(index)

        answer = [0] * len(arr)
        for spots in places.values():
            count = len(spots)
            ahead = sum(spots)
            behind = 0
            for seen, spot in enumerate(spots):
                ahead -= spot
                left = seen * spot - behind
                right = ahead - (count - seen - 1) * spot
                answer[spot] = left + right
                behind += spot
        return answer
