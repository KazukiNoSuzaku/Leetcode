# Author: Kaustav Ghosh
# Problem: Stamping the Grid
# Approach: Stamps may overlap freely, so there is no choosing between them: every placement that avoids the occupied cells should simply be used, and the only question is whether their union then covers every empty cell. Testing a placement means asking whether a rectangle holds any occupied cell, which a running two-dimensional sum of the occupancy answers in constant time per placement. Marking what the accepted placements cover would be far too slow done cell by cell, so each is recorded as four corner adjustments in a two-dimensional difference grid, and one accumulating sweep turns those adjustments into the coverage count of every cell. The answer is no as soon as some empty cell ends that sweep uncovered.

class Solution(object):
    def possibleToStamp(self, grid, stampHeight, stampWidth):
        """
        :type grid: List[List[int]]
        :type stampHeight: int
        :type stampWidth: int
        :rtype: bool
        """
        rows = len(grid)
        columns = len(grid[0])

        filled = [[0] * (columns + 1) for _ in range(rows + 1)]
        for row in range(rows):
            above = filled[row]
            here = filled[row + 1]
            line = grid[row]
            for column in range(columns):
                here[column + 1] = (line[column] + above[column + 1]
                                    + here[column] - above[column])

        changes = [[0] * (columns + 2) for _ in range(rows + 2)]
        for row in range(rows - stampHeight + 1):
            bottom = row + stampHeight
            top_row = filled[row]
            bottom_row = filled[bottom]
            for column in range(columns - stampWidth + 1):
                right = column + stampWidth
                occupied = (bottom_row[right] - top_row[right]
                            - bottom_row[column] + top_row[column])
                if occupied == 0:
                    changes[row][column] += 1
                    changes[bottom][column] -= 1
                    changes[row][right] -= 1
                    changes[bottom][right] += 1

        covered = [[0] * (columns + 1) for _ in range(rows + 1)]
        for row in range(rows):
            line = grid[row]
            previous = covered[row - 1] if row else None
            current = covered[row]
            adjust = changes[row]
            for column in range(columns):
                value = adjust[column]
                if row:
                    value += previous[column]
                if column:
                    value += current[column - 1]
                if row and column:
                    value -= previous[column - 1]
                current[column] = value
                if line[column] == 0 and value == 0:
                    return False
        return True
