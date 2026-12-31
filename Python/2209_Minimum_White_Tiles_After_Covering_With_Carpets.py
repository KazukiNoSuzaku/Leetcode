# Author: Kaustav Ghosh
# Problem: Minimum White Tiles After Covering With Carpets
# Approach: Carpets may overlap and may hang past the end, but an optimal arrangement never needs either, so every carpet can be taken to start exactly where some earlier carpet left off and the floor can be scanned left to right deciding, at each tile, whether a carpet ends there. Reading positions from the right end inward, the state is how much floor is still to be covered and how many carpets remain, and at each step the choice is to leave the current tile exposed, paying one if it is white, or to spend a carpet that covers it along with the tiles before it. Keeping only the previous carpet count's row makes the whole table a pair of rows over the floor length.

class Solution(object):
    def minimumWhiteTiles(self, floor, numCarpets, carpetLen):
        """
        :type floor: str
        :type numCarpets: int
        :type carpetLen: int
        :rtype: int
        """
        length = len(floor)
        white = [0] * (length + 1)
        for index, tile in enumerate(floor):
            white[index + 1] = white[index] + (tile == '1')
        if numCarpets * carpetLen >= length:
            return 0

        previous = list(white)
        for _ in range(numCarpets):
            current = [0] * (length + 1)
            for prefix in range(1, length + 1):
                exposed = current[prefix - 1] + (floor[prefix - 1] == '1')
                covered = previous[prefix - carpetLen] if prefix >= carpetLen else 0
                current[prefix] = covered if covered < exposed else exposed
            previous = current
        return previous[length]
