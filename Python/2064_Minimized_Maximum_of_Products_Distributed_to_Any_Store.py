# Author: Kaustav Ghosh
# Problem: Minimized Maximum of Products Distributed to Any Store
# Approach: Asking whether a particular per-store limit is achievable is much easier than finding the best one: a product needing a given quantity occupies as many stores as that quantity divided by the limit, rounded up, and the limit works exactly when those store counts add up to no more than the number of stores available. That test only gets easier as the limit rises, so the achievable limits form an unbroken upper range and the smallest one can be found by binary search between one and the largest quantity. The rounding up is done with integer arithmetic so no floating point is involved.

class Solution(object):
    def minimizedMaximum(self, n, quantities):
        """
        :type n: int
        :type quantities: List[int]
        :rtype: int
        """
        def enough(limit):
            needed = 0
            for quantity in quantities:
                needed += (quantity + limit - 1) // limit
                if needed > n:
                    return False
            return True

        low = 1
        high = max(quantities)
        while low < high:
            middle = (low + high) // 2
            if enough(middle):
                high = middle
            else:
                low = middle + 1
        return low
