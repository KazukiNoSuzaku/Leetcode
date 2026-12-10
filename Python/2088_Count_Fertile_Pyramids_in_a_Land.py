# Author: Kaustav Ghosh
# Problem: Count Fertile Pyramids in a Land
# Approach: For each cell, the tallest pyramid that can hang from it as apex is worth knowing, because a pyramid of that height implies one of every smaller height too, so the cell contributes that height minus one plots, the subtraction dropping the single-cell case the statement excludes. That tallest height follows from the row below: a pyramid of a given height at a cell needs pyramids one shorter at the three cells beneath it, since their widening rows together cover exactly the row the taller pyramid requires, so the height is one more than the smallest of those three. Barren cells and cells off the edge contribute nothing, which caps the height at the boundaries without a special case. Inverse pyramids obey the same rule read upside down, so the grid is simply reversed row-wise and the identical pass run again.

class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        rows = len(grid)
        columns = len(grid[0])

        def count(land):
            heights = [[0] * columns for _ in range(rows)]
            found = 0
            for row in range(rows - 1, -1, -1):
                for column in range(columns):
                    if land[row][column] == 0:
                        continue
                    if row == rows - 1 or column == 0 or column == columns - 1:
                        heights[row][column] = 1
                        continue
                    below = heights[row + 1]
                    shortest = below[column - 1]
                    if below[column] < shortest:
                        shortest = below[column]
                    if below[column + 1] < shortest:
                        shortest = below[column + 1]
                    heights[row][column] = shortest + 1
                    found += shortest
            return found

        return count(grid) + count(grid[::-1])
