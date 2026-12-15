# Author: Kaustav Ghosh
# Problem: Minimum Moves to Reach Target Score
# Approach: Working forwards offers a choice at every step, but working backwards from the target the move is almost always forced, which is what makes the greedy exact: an odd target cannot have come from a doubling, so the only possible last move was an increment, while an even target is always best reached by halving, since doing so covers ground an increment never could and doublings are the scarce resource. So the target is repeatedly halved when even and decremented when odd, spending one doubling per halving, until either the target reaches one or the doublings run out; whatever remains must then be climbed one increment at a time, which costs exactly one less than the remaining value.

class Solution(object):
    def minMoves(self, target, maxDoubles):
        """
        :type target: int
        :type maxDoubles: int
        :rtype: int
        """
        moves = 0
        remaining = maxDoubles
        while target > 1 and remaining > 0:
            if target % 2 == 1:
                target -= 1
            else:
                target //= 2
                remaining -= 1
            moves += 1
        return moves + target - 1
