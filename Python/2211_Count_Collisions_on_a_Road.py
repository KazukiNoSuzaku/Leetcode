# Author: Kaustav Ghosh
# Problem: Count Collisions on a Road
# Approach: Every collision leaves the cars involved stationary forever, and each car that ever moves into the pile-up contributes exactly one to the count: a left-moving car meeting a stationary one adds one, and a head-on meeting adds one for each of the two cars. So the answer is simply the number of moving cars that are destined to collide. A car is safe only if nothing can ever stop it, which means the left-moving cars at the very start of the road, with no car to their left, and the right-moving cars at the very end, with no car to their right. Stripping those two runs away leaves a stretch in which every moving car collides, so the answer is the count of non-stationary cars in it.

class Solution(object):
    def countCollisions(self, directions):
        """
        :type directions: str
        :rtype: int
        """
        left = 0
        right = len(directions)
        while left < right and directions[left] == 'L':
            left += 1
        while right > left and directions[right - 1] == 'R':
            right -= 1

        collisions = 0
        for index in range(left, right):
            if directions[index] != 'S':
                collisions += 1
        return collisions
