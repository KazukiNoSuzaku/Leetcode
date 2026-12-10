# Author: Kaustav Ghosh
# Problem: Range Frequency Queries
# Approach: A query asks how many times one value occurs inside a span, so grouping the positions by the value standing there answers it without touching the rest of the array. Because the array is scanned front to back when building those groups, each value's list of positions comes out already sorted, which means a query is two binary searches on the list for that value: one for where the span starts and one for just past where it ends, and their difference is the count. A value never seen at all has no list and answers zero immediately, so queries cost only the logarithm of how often the value occurs rather than the length of the span.

import bisect


class RangeFreqQuery(object):

    def __init__(self, arr):
        """
        :type arr: List[int]
        """
        from collections import defaultdict
        self.places = defaultdict(list)
        for index, value in enumerate(arr):
            self.places[value].append(index)

    def query(self, left, right, value):
        """
        :type left: int
        :type right: int
        :type value: int
        :rtype: int
        """
        spots = self.places.get(value)
        if not spots:
            return 0
        return bisect.bisect_right(spots, right) - bisect.bisect_left(spots, left)


# Your RangeFreqQuery object will be instantiated and called as such:
# obj = RangeFreqQuery(arr)
# param_1 = obj.query(left,right,value)
