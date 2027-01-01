# Author: Kaustav Ghosh
# Problem: Maximum Value of K Coins From Piles
# Approach: Coins only come off the top of a pile, so whatever is taken from a pile is a prefix of it and the only decision per pile is how long that prefix is; which order the piles are visited in cannot matter because the prefixes are independent. That makes it a bounded knapsack over the piles, where a pile offers one item per possible prefix length with the prefix sum as its value, and the table holds the best total for each number of coins drawn so far. Sweeping the coin count downward lets one flat table serve for all piles while still spending each pile at most once, and the work stays proportional to the coin limit times the total number of coins present.

class Solution(object):
    def maxValueOfCoins(self, piles, k):
        """
        :type piles: List[List[int]]
        :type k: int
        :rtype: int
        """
        best = [0] * (k + 1)
        taken = 0
        for pile in piles:
            taken += len(pile)
            reach = taken if taken < k else k
            running = [0]
            total = 0
            for index in range(len(pile)):
                if index == k:
                    break
                total += pile[index]
                running.append(total)
            for coins in range(reach, 0, -1):
                most = coins if coins < len(running) - 1 else len(running) - 1
                candidate = best[coins]
                for take in range(1, most + 1):
                    through = best[coins - take] + running[take]
                    if through > candidate:
                        candidate = through
                best[coins] = candidate
        return best[k]
