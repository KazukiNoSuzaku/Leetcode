# Author: Kaustav Ghosh
# Problem: Minimum Time to Remove All Cars Containing Illegal Goods
# Approach: Whatever is done, the train ends up split into a prefix cleared by removals from the left, a suffix cleared by removals from the right, and whatever lies between handled by the costlier middle removals, so the answer is the best over every position of that split. For a prefix of a given length the cheapest treatment follows a short recurrence: each further car either costs two if it carries illegal goods and nothing otherwise, or the whole prefix is swept away from the left end at one unit per car, whichever is less. The suffix obeys the mirror recurrence computed from the right. Adding the two tables position by position and taking the smallest total gives the answer in two linear passes.

class Solution(object):
    def minimumTime(self, s):
        """
        :type s: str
        :rtype: int
        """
        total = len(s)

        prefix = [0] * (total + 1)
        for index in range(total):
            carried = prefix[index] + (2 if s[index] == '1' else 0)
            swept = index + 1
            prefix[index + 1] = carried if carried < swept else swept

        suffix = [0] * (total + 1)
        for index in range(total - 1, -1, -1):
            carried = suffix[index + 1] + (2 if s[index] == '1' else 0)
            swept = total - index
            suffix[index] = carried if carried < swept else swept

        best = None
        for boundary in range(total + 1):
            cost = prefix[boundary] + suffix[boundary]
            if best is None or cost < best:
                best = cost
        return best
