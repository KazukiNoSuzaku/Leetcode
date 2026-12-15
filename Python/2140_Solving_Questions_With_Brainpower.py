# Author: Kaustav Ghosh
# Problem: Solving Questions With Brainpower
# Approach: Solving a question forbids the next several, and skipping one costs nothing, so the best total obtainable from a given question onward depends only on that question's position and nothing about how it was reached. Working from the last question backwards therefore settles each position once: either the question is solved, earning its points plus whatever the first question past its rest period offers, or it is skipped, leaving exactly what the next question offers. Taking the larger of those two at each position fills the table in one backward pass, and a rest period running past the end simply contributes nothing, which an extra zero entry at the far end supplies without a bounds check.

class Solution(object):
    def mostPoints(self, questions):
        """
        :type questions: List[List[int]]
        :rtype: int
        """
        total = len(questions)
        best = [0] * (total + 1)
        for index in range(total - 1, -1, -1):
            points, rest = questions[index]
            following = index + rest + 1
            solved = points + (best[following] if following <= total else 0)
            skipped = best[index + 1]
            best[index] = solved if solved > skipped else skipped
        return best[0]
