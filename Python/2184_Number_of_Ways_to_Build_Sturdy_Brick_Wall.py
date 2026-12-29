# Author: Kaustav Ghosh
# Problem: Number of Ways to Build Sturdy Brick Wall
# Approach: A row is fully described by where its internal joins fall, since those positions give back the brick widths in order, and the wall is sturdy exactly when adjacent rows share no join position. With the width at most ten there are only nine possible join positions, so every row layout is enumerated once as a set of those positions and the wall becomes a chain of row choices with consecutive sets disjoint. Summing over all compatible predecessors row by row would cost the square of the number of layouts at every height, so instead each step runs a subset-sum transform over the join sets: the running totals are turned into totals over all subsets, after which a row's predecessors are read off in one lookup at the complement of its own join set.

class Solution(object):
    def buildWall(self, height, width, bricks):
        """
        :type height: int
        :type width: int
        :type bricks: List[int]
        :rtype: int
        """
        MOD = 10 ** 9 + 7
        joins = width - 1
        size = 1 << joins
        full = size - 1

        layouts = []

        def lay(position, mask):
            if position == width:
                layouts.append(mask)
                return
            for brick in bricks:
                reached = position + brick
                if reached > width:
                    continue
                if reached < width:
                    lay(reached, mask | (1 << (reached - 1)))
                else:
                    lay(reached, mask)

        lay(0, 0)
        if not layouts:
            return 0

        current = [0] * size
        for mask in layouts:
            current[mask] += 1

        for _ in range(height - 1):
            totals = list(current)
            for bit in range(joins):
                step = 1 << bit
                for mask in range(size):
                    if mask & step:
                        totals[mask] = (totals[mask] + totals[mask ^ step]) % MOD
            following = [0] * size
            for mask in layouts:
                following[mask] = totals[full ^ mask] % MOD
            current = following

        return sum(current) % MOD
