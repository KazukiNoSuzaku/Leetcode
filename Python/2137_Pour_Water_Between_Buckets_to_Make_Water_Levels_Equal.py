# Author: Kaustav Ghosh
# Problem: Pour Water Between Buckets to Make Water Levels Equal
# Approach: Pouring destroys water, so a higher common level is strictly harder to reach than a lower one, which means the achievable levels form an unbroken range starting from zero and the highest of them can be found by binary searching the level itself rather than by planning any pours. Checking a candidate level needs only two totals: how much surplus the buckets above it can give up, and how much the buckets below it need, the latter inflated because only part of every poured gallon arrives. Sorting the buckets once and keeping their running totals turns each check into a binary search for where the level falls plus a little arithmetic, so the whole search costs barely more than the sort, and the loop runs a fixed number of halvings chosen to settle the answer far inside the tolerance allowed.

class Solution(object):
    def equalizeWater(self, buckets, loss):
        """
        :type buckets: List[int]
        :type loss: int
        :rtype: float
        """
        import bisect
        buckets.sort()
        total = len(buckets)
        running = [0] * (total + 1)
        for index in range(total):
            running[index + 1] = running[index] + buckets[index]
        arriving = (100 - loss) / 100.0

        def reachable(level):
            split = bisect.bisect_left(buckets, level)
            needed = level * split - running[split]
            spare = (running[total] - running[split]) - level * (total - split)
            return spare * arriving >= needed

        low = 0.0
        high = float(buckets[total - 1])
        for _ in range(60):
            middle = (low + high) / 2
            if reachable(middle):
                low = middle
            else:
                high = middle
        return low
