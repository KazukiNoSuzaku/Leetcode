# Author: Kaustav Ghosh
# Problem: Minimum Operations to Remove Adjacent Ones in Matrix
# Approach: Each operation clears one cell, and the requirement is that no two neighbouring cells both survive, so the cells cleared must include at least one endpoint of every neighbouring pair of ones, which is a minimum vertex cover of the graph those pairs form. Colouring the grid like a chessboard makes that graph bipartite, since neighbours always differ in colour, and for a bipartite graph the smallest vertex cover equals the largest matching, so the answer is the size of a maximum matching. That matching is found by Hopcroft and Karp's method, which repeatedly layers the graph by breadth-first search from the still-unmatched cells of one colour and then augments along many shortest paths at once, rather than one path per search; both the layering and the augmenting walks use explicit queues and stacks, since a grid of ninety thousand cells would exhaust the recursion limit many times over.

class Solution(object):
    def minimumOperations(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        from collections import deque
        rows = len(grid)
        columns = len(grid[0])
        cells = rows * columns

        adjacency = [[] for _ in range(cells)]
        dark = []
        for row in range(rows):
            for column in range(columns):
                if grid[row][column] == 0 or (row + column) % 2 == 0:
                    continue
                here = row * columns + column
                dark.append(here)
                if row > 0 and grid[row - 1][column]:
                    adjacency[here].append(here - columns)
                if row + 1 < rows and grid[row + 1][column]:
                    adjacency[here].append(here + columns)
                if column > 0 and grid[row][column - 1]:
                    adjacency[here].append(here - 1)
                if column + 1 < columns and grid[row][column + 1]:
                    adjacency[here].append(here + 1)

        INFINITE = float('inf')
        pair_dark = [-1] * cells
        pair_light = [-1] * cells
        matched = 0

        while True:
            layer = [INFINITE] * cells
            queue = deque()
            for node in dark:
                if pair_dark[node] == -1:
                    layer[node] = 0
                    queue.append(node)
            reached = False
            while queue:
                node = queue.popleft()
                for other in adjacency[node]:
                    partner = pair_light[other]
                    if partner == -1:
                        reached = True
                    elif layer[partner] == INFINITE:
                        layer[partner] = layer[node] + 1
                        queue.append(partner)
            if not reached:
                break

            for start in dark:
                if pair_dark[start] != -1:
                    continue
                stack = [(start, 0)]
                trail = []
                while stack:
                    node, position = stack[-1]
                    if position == len(adjacency[node]):
                        stack.pop()
                        layer[node] = INFINITE
                        if trail:
                            trail.pop()
                        continue
                    stack[-1] = (node, position + 1)
                    other = adjacency[node][position]
                    partner = pair_light[other]
                    if partner == -1:
                        trail.append((node, other))
                        for one, two in trail:
                            pair_dark[one] = two
                            pair_light[two] = one
                        matched += 1
                        stack = []
                        break
                    if layer[partner] == layer[node] + 1:
                        trail.append((node, other))
                        stack.append((partner, 0))
        return matched
