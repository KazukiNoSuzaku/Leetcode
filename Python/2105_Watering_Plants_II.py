# Author: Kaustav Ghosh
# Problem: Watering Plants II
# Approach: The two gardeners work inward from opposite ends and each covers a fixed share of the row, so the only real decision is the middle plant when the count is odd, which both of them reach at the same moment. Everything before that is forced: each gardener waters the next plant on their side, refilling first if their can falls short, so one pass with a pointer and a remaining-water figure per gardener accumulates all the refills. For the middle plant the gardener holding more water takes it, since that is the choice least likely to need a refill, and only if even that one falls short does a final refill get counted.

class Solution(object):
    def minimumRefill(self, plants, capacityA, capacityB):
        """
        :type plants: List[int]
        :type capacityA: int
        :type capacityB: int
        :rtype: int
        """
        left = 0
        right = len(plants) - 1
        water_a = capacityA
        water_b = capacityB
        refills = 0
        while left < right:
            if water_a < plants[left]:
                refills += 1
                water_a = capacityA
            water_a -= plants[left]
            left += 1
            if water_b < plants[right]:
                refills += 1
                water_b = capacityB
            water_b -= plants[right]
            right -= 1
        if left == right:
            if max(water_a, water_b) < plants[left]:
                refills += 1
        return refills
