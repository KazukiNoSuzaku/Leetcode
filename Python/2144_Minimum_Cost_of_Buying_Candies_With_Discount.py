# Author: Kaustav Ghosh
# Problem: Minimum Cost of Buying Candies With Discount
# Approach: Every third candy comes free provided it is no dearer than the two paid for alongside it, so the saving is maximised by giving away the most expensive candies that can qualify. Sorting from dearest to cheapest and then grouping in threes does exactly that: within each group the two dearest are paid for and the third, being the cheapest of the three, always satisfies the condition. So the answer is the total of every candy whose position in that descending order is not the last of a group of three, which one pass can add up.

class Solution(object):
    def minimumCost(self, cost):
        """
        :type cost: List[int]
        :rtype: int
        """
        total = 0
        for position, price in enumerate(sorted(cost, reverse=True)):
            if position % 3 != 2:
                total += price
        return total
