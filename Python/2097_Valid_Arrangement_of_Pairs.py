# Author: Kaustav Ghosh
# Problem: Valid Arrangement of Pairs
# Approach: Reading each pair as a directed step from its first value to its second turns the task into walking every step exactly once, which is a trail through the whole graph and exists precisely because the problem promises an arrangement. Such a trail must begin at a value with one more outgoing step than incoming, if any value is out of balance, and otherwise anywhere with a step to take. The trail is then built by repeatedly taking an unused step out of the current value until stuck, retreating and recording values as they run dry, which yields the trail in reverse; this is done with an explicit stack rather than recursion because the graph may hold a hundred thousand steps. Consecutive values of the finished walk are the pairs in order.

class Solution(object):
    def validArrangement(self, pairs):
        """
        :type pairs: List[List[int]]
        :rtype: List[List[int]]
        """
        from collections import defaultdict
        onward = defaultdict(list)
        outgoing = defaultdict(int)
        incoming = defaultdict(int)
        for start, finish in pairs:
            onward[start].append(finish)
            outgoing[start] += 1
            incoming[finish] += 1

        begin = pairs[0][0]
        for value in outgoing:
            if outgoing[value] - incoming[value] == 1:
                begin = value
                break

        walk = []
        stack = [begin]
        while stack:
            value = stack[-1]
            if onward[value]:
                stack.append(onward[value].pop())
            else:
                walk.append(stack.pop())
        walk.reverse()
        return [[walk[index], walk[index + 1]] for index in range(len(walk) - 1)]
