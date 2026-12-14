# Author: Kaustav Ghosh
# Problem: Recover the Original Array
# Approach: Sorting the given values puts the smallest first, and that value must be the lowered form of the smallest original element, because every lowered value is below its own raised partner and the smallest original gives the smallest of both kinds. Its raised partner is therefore one of the other values, so the shift is pinned down by trying each of them in turn; the gap between the two must be positive and even, since it equals twice the shift. With a shift assumed, the pairing is forced: the smallest value still unclaimed must be a lowered one and its partner is exactly that value plus twice the shift, so a tally of the remaining values either pairs everything off or proves the assumed shift impossible. The first shift that pairs everything gives the original array.

class Solution(object):
    def recoverArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        from collections import Counter
        nums.sort()
        total = len(nums)
        for candidate in range(1, total):
            gap = nums[candidate] - nums[0]
            if gap <= 0 or gap % 2 == 1:
                continue
            shift = gap // 2
            remaining = Counter(nums)
            recovered = []
            workable = True
            for value in sorted(remaining):
                while remaining[value] > 0:
                    partner = value + 2 * shift
                    if remaining[partner] <= 0:
                        workable = False
                        break
                    remaining[value] -= 1
                    remaining[partner] -= 1
                    recovered.append(value + shift)
                if not workable:
                    break
            if workable and len(recovered) == total // 2:
                return recovered
        return []
