# Author: Kaustav Ghosh
# Problem: Minimum Operations to Make the Array Alternating
# Approach: The finished array holds one value throughout its even positions and a different value throughout its odd ones, so the cost of a choice is simply how many positions already disagree, which is each side's length minus how often the chosen value already appears there. Tallying the two sides separately, the obvious choice is each side's most common value, and that works unless both sides agree on the same value, in which case one of them must settle for its runner-up. Keeping the two most common values from each side and trying the four pairings, skipping only the pairing where both choose the same value, covers that case without any reasoning about which side should yield.

class Solution(object):
    def minimumOperations(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        from collections import Counter
        total = len(nums)
        if total == 1:
            return 0
        even_counts = Counter(nums[0::2])
        odd_counts = Counter(nums[1::2])
        even_size = (total + 1) // 2
        odd_size = total // 2

        even_best = even_counts.most_common(2) + [(0, 0), (0, 0)]
        odd_best = odd_counts.most_common(2) + [(0, 0), (0, 0)]

        best = None
        for even_value, even_seen in even_best[:2]:
            for odd_value, odd_seen in odd_best[:2]:
                if even_value == odd_value and even_value != 0:
                    continue
                cost = (even_size - even_seen) + (odd_size - odd_seen)
                if best is None or cost < best:
                    best = cost
        return best
