# Author: Kaustav Ghosh
# Problem: Minimum Cost to Set Cooking Time
# Approach: The same duration can often be entered two ways, since any seconds figure from sixty to ninety-nine can instead be expressed as one fewer minute plus sixty more seconds, so every legal minutes figure is tried and the seconds that would accompany it checked for being within range. Each surviving pair becomes a number whose decimal form is exactly the sequence of digits to be pushed, with leading zeros dropped because the microwave does not require them and pushing them would only add cost. Walking that digit sequence while remembering where the finger rests adds a move charge whenever the next digit differs from the current position and a push charge every time, and the cheapest sequence over all pairs is the answer.

class Solution(object):
    def minCostSetTime(self, startAt, moveCost, pushCost, targetSeconds):
        """
        :type startAt: int
        :type moveCost: int
        :type pushCost: int
        :type targetSeconds: int
        :rtype: int
        """
        best = None
        for minutes in range(100):
            seconds = targetSeconds - 60 * minutes
            if seconds < 0 or seconds > 99:
                continue
            cost = 0
            finger = startAt
            for char in str(minutes * 100 + seconds):
                digit = int(char)
                if digit != finger:
                    cost += moveCost
                    finger = digit
                cost += pushCost
            if best is None or cost < best:
                best = cost
        return best
