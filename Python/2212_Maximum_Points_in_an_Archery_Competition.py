# Author: Kaustav Ghosh
# Problem: Maximum Points in an Archery Competition
# Approach: Winning a section means putting strictly more arrows there than the opponent did, so the cheapest way to win any section costs exactly one arrow more than the opponent spent on it and there is never a reason to spend more. That makes the whole problem a choice of which sections to win, and with only twelve sections every subset can be tried: the cost of a subset is the sum of those minimum winning amounts, and the score is the sum of the section numbers. Arrows left over after a winning subset is paid for can be dumped into any section that was conceded, since losing a section by a wider margin changes nothing, so they go into section zero which is worth no points anyway.

class Solution(object):
    def maximumBobPoints(self, numArrows, aliceArrows):
        """
        :type numArrows: int
        :type aliceArrows: List[int]
        :rtype: List[int]
        """
        sections = len(aliceArrows)
        best_score = -1
        best_choice = 0

        for choice in range(1 << sections):
            cost = 0
            score = 0
            for section in range(sections):
                if choice >> section & 1:
                    cost += aliceArrows[section] + 1
                    score += section
            if cost <= numArrows and score > best_score:
                best_score = score
                best_choice = choice

        answer = [0] * sections
        spent = 0
        for section in range(sections):
            if best_choice >> section & 1:
                answer[section] = aliceArrows[section] + 1
                spent += answer[section]
        answer[0] += numArrows - spent
        return answer
