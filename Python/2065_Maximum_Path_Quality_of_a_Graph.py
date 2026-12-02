# Author: Kaustav Ghosh
# Problem: Maximum Path Quality of a Graph
# Approach: Every edge costs at least ten and the whole budget is at most a hundred, so no walk can use more than ten edges, and with at most four edges leaving any node the number of walks worth exploring is small enough to enumerate outright. A depth-first search from the start therefore tries every affordable walk, abandoning a branch the moment the next edge exceeds the remaining budget. Nodes may be revisited but their value counts once, which a per-node visit counter handles: the value is added only when a node is entered for the first time and the counter is restored on the way back out. Since the walk must finish where it began, the running quality is offered as a candidate answer whenever the search is standing on the start node.

class Solution(object):
    def maximalPathQuality(self, values, edges, maxTime):
        """
        :type values: List[int]
        :type edges: List[List[int]]
        :type maxTime: int
        :rtype: int
        """
        total = len(values)
        neighbours = [[] for _ in range(total)]
        for first, second, cost in edges:
            neighbours[first].append((second, cost))
            neighbours[second].append((first, cost))

        visits = [0] * total
        visits[0] = 1
        best = [0]

        def walk(node, remaining, quality):
            if node == 0 and quality > best[0]:
                best[0] = quality
            for following, cost in neighbours[node]:
                if cost <= remaining:
                    gained = values[following] if visits[following] == 0 else 0
                    visits[following] += 1
                    walk(following, remaining - cost, quality + gained)
                    visits[following] -= 1

        walk(0, maxTime, values[0])
        return best[0]
