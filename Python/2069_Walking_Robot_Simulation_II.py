# Author: Kaustav Ghosh
# Problem: Walking Robot Simulation II
# Approach: Turning only when the next cell would leave the grid confines the robot to the boundary ring, and once on it the robot traces the same cycle for ever, so the whole ring is laid out once as the sequence of positions and headings the robot occupies after one step, two steps, and so on. A step instruction then only has to add to a running total and every query is a lookup at that total reduced modulo the ring's length, which handles instructions far larger than the ring without simulating anything. The one position needing care is the corner the robot starts from: it begins there facing along the bottom edge, but it arrives back there having just come down the left edge, so the starting state is answered separately and the laid-out sequence records the returning heading instead.

class Robot(object):

    def __init__(self, width, height):
        """
        :type width: int
        :type height: int
        """
        self.ring = []
        for x in range(1, width):
            self.ring.append((x, 0, 'East'))
        for y in range(1, height):
            self.ring.append((width - 1, y, 'North'))
        for x in range(width - 2, -1, -1):
            self.ring.append((x, height - 1, 'West'))
        for y in range(height - 2, -1, -1):
            self.ring.append((0, y, 'South'))
        self.taken = 0

    def step(self, num):
        """
        :type num: int
        :rtype: None
        """
        self.taken += num

    def _state(self):
        return self.ring[(self.taken - 1) % len(self.ring)]

    def getPos(self):
        """
        :rtype: List[int]
        """
        if self.taken == 0:
            return [0, 0]
        x, y, _heading = self._state()
        return [x, y]

    def getDir(self):
        """
        :rtype: str
        """
        if self.taken == 0:
            return 'East'
        _x, _y, heading = self._state()
        return heading


# Your Robot object will be instantiated and called as such:
# obj = Robot(width, height)
# obj.step(num)
# param_2 = obj.getPos()
# param_3 = obj.getDir()
