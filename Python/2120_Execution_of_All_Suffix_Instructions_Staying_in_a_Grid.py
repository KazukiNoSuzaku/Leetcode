# Author: Kaustav Ghosh
# Problem: Execution of All Suffix Instructions Staying in a Grid
# Approach: Each answer asks how far the robot gets when the instructions begin at a given point, and the runs share no state since every one of them restarts from the same square, so each is walked independently from its starting instruction until a move would leave the grid or the instructions run out. With at most five hundred instructions there are at most five hundred such walks of at most five hundred steps, which is a quarter of a million moves in the worst case and well within reach. Each move is a single coordinate shift followed by a bounds check, and the count recorded is how many instructions were carried out before stopping.

class Solution(object):
    def executeInstructions(self, n, startPos, s):
        """
        :type n: int
        :type startPos: List[int]
        :type s: str
        :rtype: List[int]
        """
        STEPS = {'L': (0, -1), 'R': (0, 1), 'U': (-1, 0), 'D': (1, 0)}
        total = len(s)
        answer = []
        for begin in range(total):
            row, column = startPos
            done = 0
            for index in range(begin, total):
                down, across = STEPS[s[index]]
                row += down
                column += across
                if not (0 <= row < n and 0 <= column < n):
                    break
                done += 1
            answer.append(done)
        return answer
