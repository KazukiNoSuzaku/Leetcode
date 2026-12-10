# Author: Kaustav Ghosh
# Problem: Minimum Cost Homecoming of a Robot in a Grid
# Approach: A move is charged for the row or column it enters rather than for the one it leaves, so the bill for a journey is simply the sum of the costs of every row and every column the robot steps into along the way. Since all those costs are at least zero, any step that moves away from home only adds rows or columns that must later be entered again, so no detour can ever help and a direct path is optimal. Every direct path enters exactly the rows strictly between the start row and the home row plus the home row itself, and likewise for the columns, so the answer is those two stretches summed and the order of the moves never matters.

class Solution(object):
    def minCost(self, startPos, homePos, rowCosts, colCosts):
        """
        :type startPos: List[int]
        :type homePos: List[int]
        :type rowCosts: List[int]
        :type colCosts: List[int]
        :rtype: int
        """
        start_row, start_column = startPos
        home_row, home_column = homePos
        total = 0
        if home_row > start_row:
            total += sum(rowCosts[start_row + 1:home_row + 1])
        else:
            total += sum(rowCosts[home_row:start_row])
        if home_column > start_column:
            total += sum(colCosts[start_column + 1:home_column + 1])
        else:
            total += sum(colCosts[home_column:start_column])
        return total
