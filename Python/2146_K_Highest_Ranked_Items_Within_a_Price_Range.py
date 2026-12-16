# Author: Kaustav Ghosh
# Problem: K Highest Ranked Items Within a Price Range
# Approach: The ranking leads with distance, and every step costs the same, so a breadth-first search from the starting cell settles every reachable cell's distance in one sweep, treating walls as impassable and both empty cells and item cells as walkable. Along the way any cell holding an item priced inside the range is recorded together with its distance, price and coordinates. Sorting those records by distance, then price, then row, then column reproduces the stated ranking exactly, since each criterion only matters where the earlier ones tie, and the first however many are returned, which naturally yields all of them when fewer than that are reachable.

class Solution(object):
    def highestRankedKItems(self, grid, pricing, start, k):
        """
        :type grid: List[List[int]]
        :type pricing: List[int]
        :type start: List[int]
        :type k: int
        :rtype: List[List[int]]
        """
        from collections import deque
        rows = len(grid)
        columns = len(grid[0])
        low, high = pricing

        seen = [[False] * columns for _ in range(rows)]
        seen[start[0]][start[1]] = True
        queue = deque([(start[0], start[1], 0)])
        found = []
        while queue:
            row, column, steps = queue.popleft()
            price = grid[row][column]
            if price > 1 and low <= price <= high:
                found.append((steps, price, row, column))
            for down, across in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                next_row = row + down
                next_column = column + across
                if (0 <= next_row < rows and 0 <= next_column < columns
                        and not seen[next_row][next_column]
                        and grid[next_row][next_column] != 0):
                    seen[next_row][next_column] = True
                    queue.append((next_row, next_column, steps + 1))

        found.sort()
        return [[row, column] for _steps, _price, row, column in found[:k]]
