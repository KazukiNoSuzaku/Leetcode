# Author: Kaustav Ghosh
# Problem: Number of Smooth Descent Periods of a Stock
# Approach: A qualifying stretch is one where each day's price is exactly one below the day before, so the days split into maximal runs of that kind and every qualifying stretch lies wholly inside one run. A run of some length contains that many stretches of length one, one fewer of length two and so on, which totals the length times one more than the length, halved. So one pass measures the runs by extending the current one whenever the price drops by exactly one and restarting it otherwise, and each completed run contributes that count, with single days falling out of the same formula.

class Solution(object):
    def getDescentPeriods(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        total = 0
        run = 0
        previous = None
        for price in prices:
            if previous is not None and previous - price == 1:
                run += 1
            else:
                total += run * (run + 1) // 2
                run = 1
            previous = price
        total += run * (run + 1) // 2
        return total
