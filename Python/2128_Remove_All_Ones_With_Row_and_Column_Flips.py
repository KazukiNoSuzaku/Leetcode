# Author: Kaustav Ghosh
# Problem: Remove All Ones With Row and Column Flips
# Approach: Flipping anything twice undoes it, so each row and each column is either flipped or not, and a cell ends up cleared exactly when its own value, its row's choice and its column's choice have an even number of ones between them. Fixing the column choices then forces every row's choice, which means the whole arrangement works only if the rows agree: two rows must be identical or exact opposites of one another, since otherwise no single set of column flips can settle both. Comparing each row against its own first entry normalises away the row's own choice, after which the grid is clearable precisely when every row normalises to the same pattern, so collecting those patterns and checking that only one distinct pattern appears settles it in a single pass.

class Solution(object):
    def removeOnes(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: bool
        """
        patterns = set()
        for row in grid:
            leading = row[0]
            patterns.add(tuple(value ^ leading for value in row))
            if len(patterns) > 1:
                return False
        return True
