# Author: Kaustav Ghosh
# Problem: Minimum Operations to Convert Number
# Approach: An operation may only be applied while the value is inside the allowed window, so the values that can ever be operated on form a small finite set and the reachable states are just that window. Every operation costs the same, which makes a breadth-first search from the starting value find the shortest sequence: each value in turn is combined with every array entry under the three operations, and any result equal to the target ends the search immediately. A result outside the window is still a legal outcome but can never be operated on again, so it is only ever checked against the target and never enqueued, and values already visited are skipped so each is expanded once.

class Solution(object):
    def minimumOperations(self, nums, start, goal):
        """
        :type nums: List[int]
        :type start: int
        :type goal: int
        :rtype: int
        """
        from collections import deque
        visited = [False] * 1001
        visited[start] = True
        queue = deque([(start, 0)])
        while queue:
            value, used = queue.popleft()
            for number in nums:
                for candidate in (value + number, value - number, value ^ number):
                    if candidate == goal:
                        return used + 1
                    if 0 <= candidate <= 1000 and not visited[candidate]:
                        visited[candidate] = True
                        queue.append((candidate, used + 1))
        return -1
