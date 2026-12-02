# Author: Kaustav Ghosh
# Problem: Number of Spaces Cleaning Robot Cleaned
# Approach: The robot's behaviour is completely determined by where it stands and which way it faces, so the walk either settles into a loop or returns to a state it has already been in, and once that happens nothing new will ever be cleaned. Recording each visited position-and-heading combination therefore gives an exact stopping condition, and since there are only four headings per square the number of states is small and bounded. Each step either advances into the next square when it is inside the room and unobstructed, or turns a quarter turn clockwise in place, and the set of squares stood on is collected separately from the set of states so repeated visits are not double counted. The loop is written iteratively because a three-hundred-square room admits far more states than the recursion limit allows.

class Solution(object):
    def numberOfCleanRooms(self, room):
        """
        :type room: List[List[int]]
        :rtype: int
        """
        rows = len(room)
        columns = len(room[0])
        HEADINGS = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        states = set()
        cleaned = set()
        row, column, heading = 0, 0, 0
        while (row, column, heading) not in states:
            states.add((row, column, heading))
            cleaned.add((row, column))
            down, across = HEADINGS[heading]
            next_row, next_column = row + down, column + across
            if (0 <= next_row < rows and 0 <= next_column < columns
                    and room[next_row][next_column] == 0):
                row, column = next_row, next_column
            else:
                heading = (heading + 1) % 4
        return len(cleaned)
