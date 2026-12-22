# Author: Kaustav Ghosh
# Problem: Remove All Ones With Row and Column Flips II
# Approach: The grid holds at most fifteen cells, so the whole configuration fits in a single integer whose bits say which cells still hold a one, and the task becomes reaching the all-clear configuration in as few moves as possible. A move is only allowed at a cell currently holding a one, and it clears that cell's entire row and column, which on the bit representation is clearing two fixed sets of bits. Because every move costs the same, a breadth-first walk outward from the starting configuration finds the shortest sequence, and recording the configurations already reached stops the search revisiting them. The row and column masks are worked out once per cell rather than rebuilt at every step.

class Solution(object):
    def removeOnes(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        from collections import deque
        rows = len(grid)
        columns = len(grid[0])

        clears = []
        for row in range(rows):
            for column in range(columns):
                mask = 0
                for other in range(columns):
                    mask |= 1 << (row * columns + other)
                for other in range(rows):
                    mask |= 1 << (other * columns + column)
                clears.append(mask)

        start = 0
        for row in range(rows):
            for column in range(columns):
                if grid[row][column]:
                    start |= 1 << (row * columns + column)

        if start == 0:
            return 0
        seen = set([start])
        queue = deque([(start, 0)])
        while queue:
            state, moves = queue.popleft()
            for cell in range(rows * columns):
                if not (state >> cell & 1):
                    continue
                following = state & ~clears[cell]
                if following == 0:
                    return moves + 1
                if following not in seen:
                    seen.add(following)
                    queue.append((following, moves + 1))
        return 0
