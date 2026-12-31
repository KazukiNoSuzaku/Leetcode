# Author: Kaustav Ghosh
# Problem: Distance to a Cycle in Undirected Graph
# Approach: The graph is one cycle with trees hanging off it, so a node of degree one can never sit on the cycle and neither can anything that becomes degree one once such nodes are stripped away. Repeatedly peeling degree-one nodes therefore leaves exactly the cycle, every node of which is at distance zero. The remaining distances are then a single breadth-first search started from all cycle nodes at once, which settles each tree node at the length of its unique path back to the cycle.

from collections import deque

class Solution(object):
    def distanceToCycle(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: List[int]
        """
        neighbours = [[] for _ in range(n)]
        degree = [0] * n
        for a, b in edges:
            neighbours[a].append(b)
            neighbours[b].append(a)
            degree[a] += 1
            degree[b] += 1

        peeled = [False] * n
        queue = deque(node for node in range(n) if degree[node] == 1)
        while queue:
            node = queue.popleft()
            peeled[node] = True
            for nxt in neighbours[node]:
                if peeled[nxt]:
                    continue
                degree[nxt] -= 1
                if degree[nxt] == 1:
                    queue.append(nxt)

        answer = [-1] * n
        ring = deque()
        for node in range(n):
            if not peeled[node]:
                answer[node] = 0
                ring.append(node)
        while ring:
            node = ring.popleft()
            for nxt in neighbours[node]:
                if answer[nxt] == -1:
                    answer[nxt] = answer[node] + 1
                    ring.append(nxt)
        return answer
