# Author: Kaustav Ghosh
# Problem: Cells in a Range on an Excel Sheet
# Approach: The range string is fixed in shape, so the two corner cells are read straight out of it by position. The required order is by column first and then by row, which is exactly a loop over the column letters with a loop over the row digits inside it, so the cells come out in order without sorting.

class Solution(object):
    def cellsInRange(self, s):
        """
        :type s: str
        :rtype: List[str]
        """
        first_column, first_row, last_column, last_row = s[0], s[1], s[3], s[4]
        cells = []
        for column in range(ord(first_column), ord(last_column) + 1):
            for row in range(int(first_row), int(last_row) + 1):
                cells.append(chr(column) + str(row))
        return cells
