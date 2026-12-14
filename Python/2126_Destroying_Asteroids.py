# Author: Kaustav Ghosh
# Problem: Destroying Asteroids
# Approach: Destroying an asteroid only ever increases the planet's mass, so taking on a lighter asteroid before a heavier one is never worse: it can only leave the planet better equipped for whatever comes next. That makes the ascending order optimal, and with the asteroids sorted the whole question is settled by one sweep that absorbs each in turn and fails the moment one outweighs the current mass. Reaching the end means every asteroid was destroyed.

class Solution(object):
    def asteroidsDestroyed(self, mass, asteroids):
        """
        :type mass: int
        :type asteroids: List[int]
        :rtype: bool
        """
        current = mass
        for asteroid in sorted(asteroids):
            if current < asteroid:
                return False
            current += asteroid
        return True
