# Author: Kaustav Ghosh
# Problem: Minimum Health to Beat Game
# Approach: Health only ever decreases and the order of the levels is fixed, so the only thing that matters is the total damage taken; the single armor use should therefore cancel as much damage as it possibly can. On a level it absorbs the smaller of the armor value and that level's damage, so the best saving available anywhere is the smaller of the armor value and the largest single damage. Health must stay above zero rather than reach it, so the starting health is the remaining total plus one.

class Solution(object):
    def minimumHealth(self, damage, armor):
        """
        :type damage: List[int]
        :type armor: int
        :rtype: int
        """
        heaviest = max(damage)
        saved = armor if armor < heaviest else heaviest
        return sum(damage) - saved + 1
