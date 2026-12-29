# Author: Kaustav Ghosh
# Problem: Number of Ways to Build House of Cards
# Approach: A row holding some number of triangles needs two cards per triangle plus one horizontal card between each adjacent pair, so its cost is three times the triangle count less one, giving the row sizes two, five, eight and so on. Each triangle above the first row must stand on a horizontal card of the row below, which forces every row to hold strictly fewer triangles than the row beneath it, so no row size repeats. Two houses differ exactly when some row differs, so a house is just a set of distinct row sizes and the count is the number of such sets adding up to the cards available, which a subset-sum tally over those sizes produces directly.

class Solution(object):
    def houseOfCards(self, n):
        """
        :type n: int
        :rtype: int
        """
        ways = [0] * (n + 1)
        ways[0] = 1
        size = 2
        while size <= n:
            for total in range(n, size - 1, -1):
                ways[total] += ways[total - size]
            size += 3
        return ways[n]
