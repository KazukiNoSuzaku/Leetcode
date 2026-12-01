# Author: Kaustav Ghosh
# Problem: Number of Valid Move Combinations On Chessboard
# Approach: A piece's whole move is settled by its destination, and since the board is only eight squares wide no piece travels more than seven squares, so every candidate move can be expanded once into the sequence of squares that piece occupies at each of the eight moments, holding still at the destination once it arrives. Staying put is itself a legal choice and appears as the sequence that never moves. Two moves conflict exactly when their sequences share a square at the same moment, which is the stated rule and also allows adjacent pieces to swap places, since that puts them on the same square at no moment. The combinations are then assembled piece by piece, rejecting a candidate the instant it conflicts with one already placed, which prunes whole branches rather than testing every full combination.

class Solution(object):
    def countCombinations(self, pieces, positions):
        """
        :type pieces: List[str]
        :type positions: List[List[int]]
        :rtype: int
        """
        DIRECTIONS = {
            'rook': [(1, 0), (-1, 0), (0, 1), (0, -1)],
            'bishop': [(1, 1), (1, -1), (-1, 1), (-1, -1)],
            'queen': [(1, 0), (-1, 0), (0, 1), (0, -1),
                      (1, 1), (1, -1), (-1, 1), (-1, -1)],
        }
        MOMENTS = 8
        count = len(pieces)

        options = []
        for index in range(count):
            row, column = positions[index]
            paths = [tuple([(row, column)] * MOMENTS)]
            for down, across in DIRECTIONS[pieces[index]]:
                for distance in range(1, 8):
                    target_row = row + down * distance
                    target_column = column + across * distance
                    if not (1 <= target_row <= 8 and 1 <= target_column <= 8):
                        break
                    path = []
                    for moment in range(MOMENTS):
                        travelled = moment if moment < distance else distance
                        path.append((row + down * travelled,
                                     column + across * travelled))
                    paths.append(tuple(path))
            options.append(paths)

        def clashes(first, second):
            for moment in range(MOMENTS):
                if first[moment] == second[moment]:
                    return True
            return False

        placed = []
        found = [0]

        def assign(index):
            if index == count:
                found[0] += 1
                return
            for path in options[index]:
                conflicted = False
                for other in placed:
                    if clashes(path, other):
                        conflicted = True
                        break
                if not conflicted:
                    placed.append(path)
                    assign(index + 1)
                    placed.pop()

        assign(0)
        return found[0]
