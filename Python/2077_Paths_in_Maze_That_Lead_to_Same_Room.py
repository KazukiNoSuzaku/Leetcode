# Author: Kaustav Ghosh
# Problem: Paths in Maze That Lead to Same Room
# Approach: A cycle of length three is a set of three rooms that are all joined to one another, so the score is just the number of triangles in the graph. Holding each room's neighbours as a set turns the search into one pass over the corridors: for a corridor between two rooms, every room adjacent to both of them completes a triangle with that corridor, and the size of the intersection of the two neighbour sets counts them all at once. Each triangle is discovered once from each of its three corridors, so the running total is divided by three at the end. Intersecting sets lets the counting happen in bulk rather than testing pairs of neighbours one by one.

class Solution(object):
    def numberOfPaths(self, n, corridors):
        """
        :type n: int
        :type corridors: List[List[int]]
        :rtype: int
        """
        neighbours = [set() for _ in range(n + 1)]
        for first, second in corridors:
            neighbours[first].add(second)
            neighbours[second].add(first)

        found = 0
        for first, second in corridors:
            found += len(neighbours[first] & neighbours[second])
        return found // 3
