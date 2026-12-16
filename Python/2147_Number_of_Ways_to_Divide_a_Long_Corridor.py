# Author: Kaustav Ghosh
# Problem: Number of Ways to Divide a Long Corridor
# Approach: Every section must hold exactly two seats, so the seats pair off in order and the pairings are forced: the first two seats belong together, the next two together, and so on, which means the corridor cannot be divided at all unless the seat count is positive and even. The only freedom left is where each divider between consecutive pairs goes, and such a divider may sit anywhere in the gap between the second seat of one pair and the first seat of the next, which offers as many positions as the distance between those two seats. The choices in different gaps are independent, so the total is the product of those distances, taken modulo the stated value.

class Solution(object):
    def numberOfWays(self, corridor):
        """
        :type corridor: str
        :rtype: int
        """
        MOD = 10 ** 9 + 7
        seats = [index for index, spot in enumerate(corridor) if spot == 'S']
        if not seats or len(seats) % 2 == 1:
            return 0
        ways = 1
        for pair in range(2, len(seats), 2):
            ways = ways * (seats[pair] - seats[pair - 1]) % MOD
        return ways
